#! python3  # noqa: E265

"""
Dialog for browsing XML color map files and managing palettes in QGIS Style Manager.
"""

# standard
from pathlib import Path

# PyQGIS
from qgis.core import Qgis, QgsStyle, QgsApplication, QgsSymbolLayerUtils
from qgis.PyQt.QtCore import Qt, QCoreApplication, QSize, QUrl
from qgis.PyQt.QtGui import QIcon, QDesktopServices, QFont
from qgis.PyQt.QtWidgets import (
    QDialog,
    QVBoxLayout,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QTreeWidget,
    QTreeWidgetItem,
    QHeaderView,
    QMessageBox,
    QFrame
)
from qgis.utils import iface as qgis_iface

# project
from scientific_color_maps.__about__ import DIR_PLUGIN_ROOT
from scientific_color_maps.toolbelt import PlgLogger, PlgOptionsManager
from scientific_color_maps.toolbelt.ramp_utils import (
    is_categorical,
    load_shipped_ramp,
    same_ramp,
)
from scientific_color_maps.toolbelt.style_sync import TAG_NAME, plugin_ramp_names

# Scientific colour maps shipped with the plugin (Fabio Crameri, version 9)
COLOR_MAPS_DIR = DIR_PLUGIN_ROOT / "resources" / "ScientificColourMaps9"
COLOR_MAPS_PATTERN = "*QGIS.xml"

# Custom data roles (fully-qualified enums: required by PyQt6, accepted by PyQt5)
# CONFLICT_ROLE flags a ramp whose name is already used in the user's style by a
# ramp NOT installed by this plugin (left untouched).
CONFLICT_ROLE = int(Qt.ItemDataRole.UserRole) + 2
# File size in bytes, used to sort the "Size" column numerically
SIZE_ROLE = int(Qt.ItemDataRole.UserRole) + 3
# Fixed display order of the category rows (General first)
ORDER_ROLE = int(Qt.ItemDataRole.UserRole) + 4

# Category keys, in display order. OBSOLETE lists the ramps installed by the
# plugin that are no longer in the shipped colour maps (e.g. naviaW, removed in
# version 9): they can only be removed.
GENERAL, CATEGORICAL, OBSOLETE = "General", "Categorical Palettes", "Obsolete"
CATEGORIES = (GENERAL, CATEGORICAL, OBSOLETE)


class SortableTreeWidgetItem(QTreeWidgetItem):
    """Tree item with a stable, meaningful sort order.

    - category rows keep their fixed order (ORDER_ROLE), whatever the column;
    - "Size" sorts on the size in bytes, not on the "12.3 KB" text;
    - "Palette" and "Status" sort on their text, then the ramp name;
    - every other column (and every tie) sorts on the ramp name, case-insensitive.

    The checked state is never used as a sort key, so checking an item does not
    move it in the list.
    """

    def __lt__(self, other):
        self_order, other_order = self.data(0, ORDER_ROLE), other.data(0, ORDER_ROLE)
        if self_order is not None and other_order is not None:
            return self_order < other_order

        tree = self.treeWidget()
        column = tree.sortColumn() if tree else 0

        if column == 3:
            self_size, other_size = self.data(3, SIZE_ROLE), other.data(3, SIZE_ROLE)
            if self_size is not None and other_size is not None and self_size != other_size:
                return self_size < other_size
        elif column in (2, 4):
            self_text, other_text = self.text(column).lower(), other.text(column).lower()
            if self_text != other_text:
                return self_text < other_text

        return self.text(0).lower() < other.text(0).lower()


class ColorRampBrowserDialog(QDialog):
    """Dialog to browse XML color map files and manage palettes in Style Manager."""

    # Status badge colours: saturated backgrounds with white text stay readable
    # on both light and dark QGIS themes. Every other widget uses the active
    # theme (palette / application stylesheet) instead of hard-coded colours.
    BADGE_COLORS = {
        "all": "#27ae60",
        "some": "#3498db",
        "none": "#7f8c8d",
        "error": "#e74c3c",
        "update": "#e67e22",
    }
    HELP_URL = "https://www.fabiocrameri.ch/colourmaps/"

    def __init__(self, parent=None):
        """Initialize the dialog."""
        super().__init__(parent)
        self.log = PlgLogger().log
        self.plg_settings = PlgOptionsManager().get_plg_settings()
        self.style = QgsStyle.defaultStyle()
        self.initial_state = {}
        self.category_items = {}
        self.outdated_ramps = {}  # ramp name -> path of its (newer) file

        self.setup_ui()
        self.load_xml_files()

    def setup_ui(self):
        """Set up the user interface."""
        self.setWindowTitle(self.tr("Scientific Color Maps"))
        self.setMinimumSize(750, 500)
        self.resize(850, 550)

        # Main layout with margins
        layout = QVBoxLayout(self)
        layout.setSpacing(12)
        layout.setContentsMargins(16, 16, 16, 16)

        # Header with icon
        header_layout = QHBoxLayout()
        header_layout.setSpacing(10)

        icon_label = QLabel()
        icon_label.setPixmap(QgsApplication.getThemeIcon("propertyicons/symbology.svg").pixmap(32, 32))
        header_layout.addWidget(icon_label)

        title_label = QLabel(self.tr("Color Map Palettes"))
        title_font = QFont(title_label.font())
        title_font.setPointSizeF(title_font.pointSizeF() * 1.3)
        title_font.setBold(True)
        title_label.setFont(title_font)
        header_layout.addWidget(title_label)

        header_layout.addStretch()

        # Status badge
        self.status_badge = QLabel()
        self._set_badge("", "some")
        header_layout.addWidget(self.status_badge)

        layout.addLayout(header_layout)

        # Separator
        separator = QFrame()
        separator.setFrameShape(QFrame.Shape.HLine)
        separator.setFrameShadow(QFrame.Shadow.Sunken)
        layout.addWidget(separator)

        # Tree widget
        self.file_tree = QTreeWidget()
        self.file_tree.setHeaderLabels([
            self.tr("Color Ramp"),
            self.tr("Preview"),
            self.tr("Palette"),
            self.tr("Size"),
            self.tr("Status"),
        ])
        self.file_tree.setAlternatingRowColors(True)
        self.file_tree.setRootIsDecorated(True)
        self.file_tree.setSortingEnabled(True)
        self.file_tree.sortByColumn(0, Qt.SortOrder.AscendingOrder)
        self.file_tree.setIndentation(20)
        self.file_tree.setAnimated(True)
        self.file_tree.setIconSize(QSize(100, 16))
        self.file_tree.itemChanged.connect(self.on_item_changed)

        header = self.file_tree.header()
        header.setSectionResizeMode(0, QHeaderView.ResizeMode.Stretch)
        header.setSectionResizeMode(1, QHeaderView.ResizeMode.Fixed)
        header.resizeSection(1, 120)
        header.setSectionResizeMode(2, QHeaderView.ResizeMode.ResizeToContents)
        header.setSectionResizeMode(3, QHeaderView.ResizeMode.ResizeToContents)
        header.setSectionResizeMode(4, QHeaderView.ResizeMode.ResizeToContents)

        layout.addWidget(self.file_tree)

        # Info bar
        info_layout = QHBoxLayout()
        info_layout.setSpacing(8)

        info_icon = QLabel()
        info_icon.setPixmap(QgsApplication.getThemeIcon("mIconInfo.svg").pixmap(16, 16))
        info_layout.addWidget(info_icon)

        self.status_label = QLabel()
        info_layout.addWidget(self.status_label)

        info_layout.addStretch()
        layout.addLayout(info_layout)

        # Selection buttons
        select_layout = QHBoxLayout()
        select_layout.setSpacing(8)

        self.select_all_btn = QPushButton(self.tr("Select All"))
        self.select_all_btn.setIcon(QgsApplication.getThemeIcon("mActionSelectAll.svg"))
        self.select_all_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        self.select_all_btn.clicked.connect(self.select_all)
        select_layout.addWidget(self.select_all_btn)

        self.select_none_btn = QPushButton(self.tr("Select None"))
        self.select_none_btn.setIcon(QgsApplication.getThemeIcon("mActionDeselectAll.svg"))
        self.select_none_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        self.select_none_btn.clicked.connect(self.select_none)
        select_layout.addWidget(self.select_none_btn)

        self.restore_btn = QPushButton(self.tr("Restore"))
        self.restore_btn.setIcon(QgsApplication.getThemeIcon("mActionUndo.svg"))
        self.restore_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        self.restore_btn.clicked.connect(self.restore_selection)
        select_layout.addWidget(self.restore_btn)

        select_layout.addStretch()

        self.style_manager_btn = QPushButton(self.tr("Style Manager"))
        self.style_manager_btn.setIcon(QgsApplication.getThemeIcon("propertyicons/symbology.svg"))
        self.style_manager_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        self.style_manager_btn.clicked.connect(self.open_style_manager)
        select_layout.addWidget(self.style_manager_btn)

        self.help_btn = QPushButton(self.tr("Help"))
        self.help_btn.setIcon(QgsApplication.getThemeIcon("mActionHelpContents.svg"))
        self.help_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        self.help_btn.clicked.connect(self.open_help)
        select_layout.addWidget(self.help_btn)

        layout.addLayout(select_layout)

        # Action buttons
        btn_layout = QHBoxLayout()
        btn_layout.setSpacing(10)
        btn_layout.addStretch()

        # shown only when installed ramps differ from the shipped ones
        self.update_btn = QPushButton()
        self.update_btn.setIcon(QgsApplication.getThemeIcon("mActionRefresh.svg"))
        self.update_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        self.update_btn.clicked.connect(self.update_outdated)
        self.update_btn.setVisible(False)
        btn_layout.addWidget(self.update_btn)

        self.apply_btn = QPushButton(self.tr("Apply Changes"))
        self.apply_btn.setIcon(QgsApplication.getThemeIcon("mActionSaveAllEdits.svg"))
        self.apply_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        self.apply_btn.clicked.connect(self.apply_changes)
        self.apply_btn.setEnabled(False)
        apply_font = QFont(self.apply_btn.font())
        apply_font.setBold(True)
        self.apply_btn.setFont(apply_font)
        btn_layout.addWidget(self.apply_btn)

        self.close_btn = QPushButton(self.tr("Close"))
        self.close_btn.setIcon(QgsApplication.getThemeIcon("mIconClose.svg"))
        self.close_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        self.close_btn.clicked.connect(self.close)
        btn_layout.addWidget(self.close_btn)

        layout.addLayout(btn_layout)

    def tr(self, message: str) -> str:
        """Get translation for a string."""
        return QCoreApplication.translate(self.__class__.__name__, message)

    def _set_badge(self, text: str, state: str):
        """Update the status badge text and colour.

        :param text: text displayed in the badge
        :param state: one of the BADGE_COLORS keys ("all", "some", "none", "error")
        """
        self.status_badge.setText(text)
        self.status_badge.setStyleSheet(
            "QLabel {"
            f" background-color: {self.BADGE_COLORS[state]};"
            " color: white;"
            " padding: 4px 10px;"
            " border-radius: 10px;"
            "}"
        )

    def open_help(self):
        """Open the Scientific Colour Maps website."""
        QDesktopServices.openUrl(QUrl(self.HELP_URL))

    def open_style_manager(self):
        """Open the QGIS Style Manager dialog."""
        try:
            qgis_iface.showStyleManager()
        except Exception as e:
            self.log(
                message=f"Could not open Style Manager: {e}",
                log_level=Qgis.MessageLevel.Warning,
            )

    def format_file_size(self, size_bytes: int) -> str:
        """Format file size in human-readable format."""
        for unit in ['B', 'KB', 'MB', 'GB']:
            if size_bytes < 1024:
                return f"{size_bytes:.1f} {unit}"
            size_bytes /= 1024
        return f"{size_bytes:.1f} TB"

    def get_ramp_name_from_filename(self, filename: str) -> str:
        """Extract ramp name from XML filename."""
        name = filename
        if name.endswith('.xml'):
            name = name[:-4]
        if name.endswith('_QGIS'):
            name = name[:-5]
        return name

    def find_xml_files_by_category(self, directory: Path, pattern: str) -> dict:
        """
        Find XML files and organize them by category.

        Returns a dict with two keys:
        - 'General': files at the root of each palette folder
        - 'Categorical Palettes': files in CategoricalPalettes subfolders
        """
        results = {
            'General': [],
            'Categorical Palettes': []
        }

        try:
            for palette_dir in sorted(directory.iterdir()):
                if not palette_dir.is_dir() or palette_dir.name.startswith('+') or palette_dir.name.startswith('.'):
                    continue

                # XML files at root of palette -> General
                for xml_file in palette_dir.glob(pattern):
                    if xml_file.is_file():
                        results['General'].append({
                            'path': xml_file,
                            'palette_name': palette_dir.name
                        })

                # XML files in CategoricalPalettes subfolder -> Categorical Palettes
                categorical_dir = palette_dir / 'CategoricalPalettes'
                if categorical_dir.is_dir():
                    for xml_file in categorical_dir.glob(pattern):
                        if xml_file.is_file():
                            results['Categorical Palettes'].append({
                                'path': xml_file,
                                'palette_name': palette_dir.name
                            })

        except PermissionError as e:
            self.log(
                message=f"Permission denied accessing directories: {e}",
                log_level=Qgis.MessageLevel.Warning,
            )

        # Sort by filename
        results['General'] = sorted(results['General'], key=lambda x: x['path'].name.lower())
        results['Categorical Palettes'] = sorted(results['Categorical Palettes'], key=lambda x: x['path'].name.lower())

        return results

    def _plugin_ramp_names(self) -> set:
        """Names of the color ramps installed by this plugin (tagged TAG_NAME).

        Only these ramps are considered "installed" and may be removed: a ramp
        with the same name created or imported by the user is never touched.
        """
        return plugin_ramp_names(self.style)

    @staticmethod
    def _is_conflict(item) -> bool:
        """True if the item's ramp name is already used by a non-plugin ramp."""
        return bool(item.data(0, CONFLICT_ROLE))

    def _installed_ramp_differs(self, ramp_name: str, file_path: Path) -> bool:
        """True if the installed ramp ramp_name differs from the one the plugin
        installs from file_path (discrete for a categorical palette).

        A file that cannot be read is not reported as an update.
        """
        file_ramp = load_shipped_ramp(file_path)
        if file_ramp is None:
            return False
        return not same_ramp(self.style.colorRamp(ramp_name), file_ramp)

    def _new_category_item(self, category: str, label: str, icon, count: int):
        """Create a bold, checkable category row (children are added by the caller)."""
        category_item = SortableTreeWidgetItem(self.file_tree)
        category_item.setData(0, ORDER_ROLE, CATEGORIES.index(category))
        category_item.setIcon(0, icon)
        category_item.setText(0, label)
        category_item.setText(3, self.tr("{} items").format(count))
        category_item.setExpanded(True)
        category_item.setFlags(category_item.flags() | Qt.ItemFlag.ItemIsUserCheckable)
        category_item.setCheckState(0, Qt.CheckState.Unchecked)

        # bold text, colours follow the active theme
        category_font = QFont(category_item.font(0))
        category_font.setBold(True)
        for col in range(5):
            category_item.setFont(col, category_font)

        self.category_items[category] = category_item
        return category_item

    def load_xml_files(self):
        """Load the colour map files, organized by category.

        Also lists the ramps installed by the plugin that are no longer shipped
        (category OBSOLETE), and flags installed ramps that differ from their file.
        """
        self.file_tree.blockSignals(True)
        self.file_tree.clear()
        self.initial_state.clear()
        self.category_items.clear()
        self.outdated_ramps = {}

        directory = COLOR_MAPS_DIR
        pattern = COLOR_MAPS_PATTERN

        if not directory.is_dir():
            self.status_label.setText(self.tr("Directory not found: {}").format(directory))
            self._set_badge(self.tr("Error"), "error")
            self.update_btn.setVisible(False)
            self.file_tree.blockSignals(False)
            return

        existing_ramps = set(self.style.colorRampNames())
        plugin_ramps = self._plugin_ramp_names()

        try:
            files_by_category = self.find_xml_files_by_category(directory, pattern)
        except Exception as e:
            self.status_label.setText(self.tr("Error searching files: {}").format(e))
            self.update_btn.setVisible(False)
            self.file_tree.blockSignals(False)
            return

        total_files = 0
        installed_count = 0
        conflict_count = 0
        shipped_ramps = set()

        category_icons = {
            GENERAL: QgsApplication.getThemeIcon("mIconFolder.svg"),
            CATEGORICAL: QgsApplication.getThemeIcon("mIconColorSwatches.svg"),
        }
        # Displayed (translated) category labels; dict keys stay untranslated
        category_labels = {
            GENERAL: self.tr("General"),
            CATEGORICAL: self.tr("Categorical Palettes"),
        }

        for category_name in (GENERAL, CATEGORICAL):
            files = files_by_category.get(category_name, [])
            if not files:
                continue

            category_item = self._new_category_item(
                category_name, category_labels[category_name],
                category_icons[category_name], len(files),
            )

            for file_info in files:
                file_path = file_info['path']
                palette_name = file_info['palette_name']

                file_item = SortableTreeWidgetItem(category_item)

                ramp_name = self.get_ramp_name_from_filename(file_path.name)
                shipped_ramps.add(ramp_name)
                is_installed = ramp_name in plugin_ramps
                # same name already used by a ramp the plugin did not install
                is_conflict = ramp_name in existing_ramps and not is_installed
                is_outdated = is_installed and self._installed_ramp_differs(ramp_name, file_path)

                file_item.setFlags(file_item.flags() | Qt.ItemFlag.ItemIsUserCheckable)
                file_item.setCheckState(
                    0, Qt.CheckState.Checked if is_installed else Qt.CheckState.Unchecked
                )

                file_item.setData(0, Qt.ItemDataRole.UserRole, str(file_path))
                file_item.setData(1, Qt.ItemDataRole.UserRole, ramp_name)
                file_item.setData(0, CONFLICT_ROLE, is_conflict)

                tooltip = ""
                if is_conflict:
                    # never overwrite nor remove the user's own ramp
                    file_item.setDisabled(True)
                    file_item.setText(4, self.tr("Name already used"))
                    tooltip = self.tr(
                        "A color ramp named '{}' already exists in your style and was "
                        "not installed by this plugin. It is left untouched."
                    ).format(ramp_name)
                elif is_outdated:
                    self.outdated_ramps[ramp_name] = str(file_path)
                    file_item.setText(4, self.tr("Update available"))
                    file_item.setIcon(4, QgsApplication.getThemeIcon("mActionRefresh.svg"))
                    tooltip = self.tr(
                        "The installed color ramp '{}' differs from the one of Scientific "
                        "colour maps 9 (the preview shows the new one). Click \"Update\" to "
                        "replace it: its tags and favourite state are kept."
                    ).format(ramp_name)
                if tooltip:
                    for col in range(5):
                        file_item.setToolTip(col, tooltip)

                self.initial_state[ramp_name] = is_installed

                file_item.setText(0, ramp_name)

                # Load SVG preview
                svg_path = file_path.parent / f"{ramp_name}.svg"
                if svg_path.exists():
                    file_item.setIcon(1, QIcon(str(svg_path)))

                file_item.setText(2, palette_name)

                try:
                    size = file_path.stat().st_size
                    file_item.setText(3, self.format_file_size(size))
                    file_item.setData(3, SIZE_ROLE, size)
                except OSError:
                    file_item.setText(3, "—")

                if is_conflict:
                    conflict_count += 1
                else:
                    total_files += 1
                if is_installed:
                    installed_count += 1

        obsolete_count = self._add_obsolete_items(sorted(plugin_ramps - shipped_ramps))

        # Update category check states
        for cat_item in self.category_items.values():
            self._update_category_check_state(cat_item)

        self.file_tree.blockSignals(False)
        self.apply_btn.setEnabled(False)
        self.update_update_button()

        # Update status
        if conflict_count:
            status = self.tr("{} palettes available ({} unavailable: name already used)").format(
                total_files, conflict_count
            )
        else:
            status = self.tr("{} palettes available").format(total_files)
        if self.outdated_ramps:
            status += " — " + self.tr("{} update(s) available").format(len(self.outdated_ramps))
        if obsolete_count:
            status += " — " + self.tr("{} no longer in version 9").format(obsolete_count)
        self.status_label.setText(status)

        if self.outdated_ramps:
            badge_state = "update"
        elif installed_count == total_files:
            badge_state = "all"
        elif installed_count == 0:
            badge_state = "none"
        else:
            badge_state = "some"

        self._set_badge(self.tr("{} installed").format(installed_count), badge_state)

    def _add_obsolete_items(self, ramp_names: list) -> int:
        """List the ramps installed by the plugin that are no longer shipped.

        They are ticked (installed) and can only be removed: untick and apply.
        The preview is drawn from the installed ramp, as there is no file.

        :param ramp_names: names of the plugin ramps without a file
        :return: number of rows added
        """
        if not ramp_names:
            return 0

        category_item = self._new_category_item(
            OBSOLETE, self.tr("No longer in version 9"),
            QgsApplication.getThemeIcon("mIconWarning.svg"), len(ramp_names),
        )
        tooltip = self.tr(
            "This color ramp was installed by an earlier version of the plugin and is no "
            "longer part of Scientific colour maps 9. Untick it and apply to remove it."
        )
        for ramp_name in ramp_names:
            item = SortableTreeWidgetItem(category_item)
            item.setFlags(item.flags() | Qt.ItemFlag.ItemIsUserCheckable)
            item.setCheckState(0, Qt.CheckState.Checked)
            item.setData(0, Qt.ItemDataRole.UserRole, "")  # no file: cannot be installed again
            item.setData(1, Qt.ItemDataRole.UserRole, ramp_name)
            item.setText(0, ramp_name)
            item.setText(3, "—")
            item.setText(4, self.tr("No longer in version 9"))

            ramp = self.style.colorRamp(ramp_name)
            if ramp is not None:
                item.setIcon(1, QgsSymbolLayerUtils.colorRampPreviewIcon(ramp, QSize(100, 16)))
            for col in range(5):
                item.setToolTip(col, tooltip)

            self.initial_state[ramp_name] = True

        return len(ramp_names)

    def _is_category_item(self, item):
        """Check if item is a category."""
        return item in self.category_items.values()

    def _update_category_check_state(self, category_item):
        """Update category checkbox based on children states."""
        if category_item is None or category_item.childCount() == 0:
            return

        children = [
            category_item.child(i)
            for i in range(category_item.childCount())
            if not self._is_conflict(category_item.child(i))
        ]
        total = len(children)
        if total == 0:
            category_item.setCheckState(0, Qt.CheckState.Unchecked)
            return

        checked = sum(1 for c in children if c.checkState(0) == Qt.CheckState.Checked)

        # Determine new state
        if checked == 0:
            new_state = Qt.CheckState.Unchecked
        elif checked == total:
            new_state = Qt.CheckState.Checked
        else:
            new_state = Qt.CheckState.PartiallyChecked

        # Apply state (blockSignals should already be True from caller)
        category_item.setCheckState(0, new_state)

    def on_item_changed(self, item, column):
        """Handle item check state change."""
        if column != 0:
            return

        self.file_tree.blockSignals(True)

        if self._is_category_item(item):
            # Category clicked — propagate to all children
            state = item.checkState(0)

            # PartiallyChecked should not occur from a user click,
            # but if it does, treat it as Checked (select all)
            if state == Qt.CheckState.PartiallyChecked:
                state = Qt.CheckState.Checked
                item.setCheckState(0, Qt.CheckState.Checked)

            # Collect all children first to avoid index shifting during sort
            children = [item.child(i) for i in range(item.childCount())]
            for child in children:
                if self._is_conflict(child):
                    continue
                child.setCheckState(0, state)
        else:
            # File item clicked — update its parent category
            parent = item.parent()
            if parent and self._is_category_item(parent):
                self._update_category_check_state(parent)

        self.file_tree.blockSignals(False)
        self.update_apply_button()

    def update_apply_button(self):
        """Enable/disable Apply button based on changes."""
        has_changes = False
        for item in self._get_file_items():
            ramp_name = item.data(1, Qt.ItemDataRole.UserRole)
            is_checked = item.checkState(0) == Qt.CheckState.Checked
            initial = self.initial_state.get(ramp_name, False)
            if is_checked != initial:
                has_changes = True
                break
        self.apply_btn.setEnabled(has_changes)
        self.update_update_button()

    def select_all(self):
        """Select all file items."""
        self.file_tree.blockSignals(True)
        for cat_item in self.category_items.values():
            children = [cat_item.child(i) for i in range(cat_item.childCount())]
            for child in children:
                if self._is_conflict(child):
                    continue
                child.setCheckState(0, Qt.CheckState.Checked)
            self._update_category_check_state(cat_item)
        self.file_tree.blockSignals(False)
        self.update_apply_button()

    def select_none(self):
        """Deselect all file items."""
        self.file_tree.blockSignals(True)
        for cat_item in self.category_items.values():
            children = [cat_item.child(i) for i in range(cat_item.childCount())]
            for child in children:
                if self._is_conflict(child):
                    continue
                child.setCheckState(0, Qt.CheckState.Unchecked)
            self._update_category_check_state(cat_item)
        self.file_tree.blockSignals(False)
        self.update_apply_button()

    def restore_selection(self):
        """Restore initial selection state."""
        self.file_tree.blockSignals(True)
        for item in self._get_file_items():
            ramp_name = item.data(1, Qt.ItemDataRole.UserRole)
            initial = self.initial_state.get(ramp_name, False)
            item.setCheckState(0, Qt.CheckState.Checked if initial else Qt.CheckState.Unchecked)

        # Update categories
        for cat_item in self.category_items.values():
            self._update_category_check_state(cat_item)

        self.file_tree.blockSignals(False)
        self.apply_btn.setEnabled(False)
        self.update_update_button()

    def _get_file_items(self):
        """Get all file items from the tree (excluding category items)."""
        items = []
        for cat_item in self.category_items.values():
            for i in range(cat_item.childCount()):
                items.append(cat_item.child(i))
        return items

    def get_pending_changes(self):
        """Get lists of ramps to install and remove.

        Only ramps tagged by this plugin can be removed, and a ramp is installed
        only if no ramp with the same name exists yet (state re-read from the
        style, in case it changed since the dialog was loaded).
        """
        existing_ramps = set(self.style.colorRampNames())
        plugin_ramps = self._plugin_ramp_names()
        to_install = []
        to_remove = []

        for item in self._get_file_items():
            if self._is_conflict(item):
                continue
            file_path = item.data(0, Qt.ItemDataRole.UserRole)
            ramp_name = item.data(1, Qt.ItemDataRole.UserRole)
            is_checked = item.checkState(0) == Qt.CheckState.Checked

            if is_checked and file_path and ramp_name not in existing_ramps:
                to_install.append((ramp_name, file_path))
            elif not is_checked and ramp_name in plugin_ramps:
                to_remove.append(ramp_name)

        return to_install, to_remove

    def apply_changes(self):
        """Apply changes after confirmation."""
        to_install, to_remove = self.get_pending_changes()

        if not to_install and not to_remove:
            return

        # Build confirmation message
        msg_parts = []
        if to_install:
            msg_parts += self._names_html(
                "➕ " + self.tr("Install {} palette(s):").format(len(to_install)),
                "#27ae60", [name for name, _ in to_install],
            )
        if to_remove:
            if msg_parts:
                msg_parts.append("")
            msg_parts += self._names_html(
                "➖ " + self.tr("Remove {} palette(s):").format(len(to_remove)),
                "#e74c3c", to_remove,
            )

        if not self._confirm(self.tr("Confirm Changes"), msg_parts):
            return

        # Apply changes
        installed_count = 0
        removed_count = 0
        errors = []

        # Note: tagSymbol() creates TAG_NAME if needed. It must not be created
        # beforehand: an unused tag is deleted at once by toolbelt.style_sync.
        for ramp_name, file_path in to_install:
            try:
                if self.style.importXml(file_path):
                    self.style.tagSymbol(
                        QgsStyle.StyleEntity.ColorrampEntity, ramp_name, [TAG_NAME]
                    )
                    # the XML files declare favorite="1": plugin ramps must not
                    # be added to the user's favorites
                    self.style.removeFavorite(
                        QgsStyle.StyleEntity.ColorrampEntity, ramp_name
                    )
                    # categorical palette: discrete, so that QGIS never blends
                    # two of its colours (the update keeps the tag)
                    if is_categorical(file_path) and not self.style.addColorRamp(
                        ramp_name, load_shipped_ramp(file_path), True
                    ):
                        errors.append(self.tr("Failed to update: {}").format(ramp_name))
                    installed_count += 1
                else:
                    errors.append(self.tr("Failed to import: {}").format(ramp_name))
            except Exception as e:
                errors.append(self.tr("Error installing {}: {}").format(ramp_name, e))

        for ramp_name in to_remove:
            try:
                if self.style.removeColorRamp(ramp_name):
                    removed_count += 1
                else:
                    errors.append(self.tr("Failed to remove: {}").format(ramp_name))
            except Exception as e:
                errors.append(self.tr("Error removing {}: {}").format(ramp_name, e))

        # Refresh the list from the style FIRST: load_xml_files() rewrites the
        # status label, so the report below must come after it to stay visible.
        self.load_xml_files()

        # Report results in the status label
        status_parts = []
        if installed_count > 0:
            status_parts.append("✓ " + self.tr("{} installed").format(installed_count))
        if removed_count > 0:
            status_parts.append("✓ " + self.tr("{} removed").format(removed_count))
        if errors:
            status_parts.append("⚠ " + self.tr("{} errors").format(len(errors)))
        if status_parts:
            self.status_label.setText(" — ".join(status_parts))

        # Errors: QGIS log panel (plugin tab) + a warning box with the details
        if errors:
            for err in errors:
                self.log(message=err, log_level=Qgis.MessageLevel.Warning)
            self.show_errors(errors)

    def _confirm(self, title: str, msg_parts: list) -> bool:
        """Ask for confirmation (OK / Cancel, Cancel by default).

        :param title: window title
        :param msg_parts: lines of the rich-text message
        :return: True if the user clicked OK
        """
        msg_box = QMessageBox(self)
        msg_box.setWindowTitle(title)
        msg_box.setTextFormat(Qt.TextFormat.RichText)
        msg_box.setText("<br>".join(msg_parts))
        msg_box.setIcon(QMessageBox.Icon.Question)
        msg_box.setStandardButtons(
            QMessageBox.StandardButton.Ok | QMessageBox.StandardButton.Cancel
        )
        msg_box.setDefaultButton(QMessageBox.StandardButton.Cancel)

        # exec() works on both PyQt5 and PyQt6 (exec_() was removed in PyQt6).
        # Its return value is an int under PyQt6, so compare the clicked button
        # instead of the return code to stay independent of enum/int semantics.
        msg_box.exec()
        return msg_box.standardButton(msg_box.clickedButton()) == QMessageBox.StandardButton.Ok

    def _names_html(self, title: str, color: str, names: list) -> list:
        """Lines of a confirmation message: a coloured title and up to 5 names."""
        lines = [f"<b style='color: {color};'>{title}</b>"]
        lines.extend(f"&nbsp;&nbsp;&nbsp;• {name}" for name in names[:5])
        if len(names) > 5:
            lines.append(
                "&nbsp;&nbsp;&nbsp;<i>{}</i>".format(
                    self.tr("... and {} more").format(len(names) - 5)
                )
            )
        return lines

    def update_update_button(self):
        """Show the Update button when installed ramps differ from their file.

        It is disabled while ticks are changed: updating reloads the list.
        """
        count = len(self.outdated_ramps)
        pending = self.apply_btn.isEnabled()
        self.update_btn.setVisible(count > 0)
        self.update_btn.setText(self.tr("Update {} palette(s)").format(count))
        self.update_btn.setEnabled(count > 0 and not pending)
        if pending:
            self.update_btn.setToolTip(self.tr("Apply or restore your changes first."))
        else:
            self.update_btn.setToolTip(
                self.tr(
                    "Replace the installed color ramps that differ from Scientific colour maps 9."
                )
            )

    def update_outdated(self):
        """Replace the installed ramps that differ from their file, after confirmation.

        QgsStyle.addColorRamp(update=True) rewrites the ramp and keeps its tags
        (so the plugin tag) and its favourite state. Layers already styled with
        a ramp keep their own copy of it, so their colours do not change.
        """
        names = sorted(self.outdated_ramps)
        if not names:
            return

        msg_parts = self._names_html(
            "⟳ " + self.tr("Update {} palette(s):").format(len(names)), "#e67e22", names
        )
        msg_parts.append("<br>" + self.tr(
            "The colours of Scientific colour maps 9 replace the installed ones. "
            "Layers already styled with these color ramps keep their colours."
        ))

        if not self._confirm(self.tr("Confirm Update"), msg_parts):
            return

        updated_count = 0
        errors = []
        for ramp_name in names:
            try:
                ramp = load_shipped_ramp(self.outdated_ramps[ramp_name])
                if ramp is None:
                    errors.append(self.tr("Failed to read: {}").format(ramp_name))
                elif self.style.addColorRamp(ramp_name, ramp, True):
                    updated_count += 1
                else:
                    errors.append(self.tr("Failed to update: {}").format(ramp_name))
            except Exception as e:
                errors.append(self.tr("Error updating {}: {}").format(ramp_name, e))

        # reload first: load_xml_files() rewrites the status label
        self.load_xml_files()

        status_parts = []
        if updated_count:
            status_parts.append("✓ " + self.tr("{} updated").format(updated_count))
        if errors:
            status_parts.append("⚠ " + self.tr("{} errors").format(len(errors)))
        if status_parts:
            self.status_label.setText(" — ".join(status_parts))

        if errors:
            for err in errors:
                self.log(message=err, log_level=Qgis.MessageLevel.Warning)
            self.show_errors(errors)

    def show_errors(self, errors: list):
        """Show the list of failed operations in a warning dialog.

        :param errors: translated error messages, one per failed operation
        """
        msg_box = QMessageBox(self)
        msg_box.setWindowTitle(self.tr("Some changes could not be applied"))
        msg_box.setIcon(QMessageBox.Icon.Warning)
        msg_box.setText(self.tr("{} change(s) could not be applied.").format(len(errors)))
        msg_box.setInformativeText(
            self.tr("See the details below. They are also written to the QGIS log panel.")
        )
        msg_box.setDetailedText("\n".join(errors))
        msg_box.setStandardButtons(QMessageBox.StandardButton.Ok)
        msg_box.exec()
