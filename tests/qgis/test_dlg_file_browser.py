#! python3  # noqa: E265

"""Colour maps dialog with Scientific colour maps 9 and ramps of an earlier version. Needs QGIS.

Run by the GitLab CI in QGIS 3.40 (Qt5) and QGIS 4 (Qt6) images:

    python -m pytest tests/qgis -o addopts=""
"""

import unittest

from qgis.core import QgsGradientColorRamp, QgsStyle
from qgis.PyQt.QtCore import Qt
from qgis.PyQt.QtGui import QColor
from qgis.testing import start_app

start_app()

from scientific_color_maps.gui import dlg_file_browser as dfb  # noqa: E402
from scientific_color_maps.toolbelt.ramp_utils import (  # noqa: E402
    load_ramp_from_xml,
    load_shipped_ramp,
    same_ramp,
)
from scientific_color_maps.toolbelt.style_sync import (  # noqa: E402
    OLD_SMART_GROUP_NAMES,
    SMART_GROUP_NAME,
    TAG_NAME,
    sync_smart_group,
)

RAMP = QgsStyle.StyleEntity.ColorrampEntity
VIK = dfb.COLOR_MAPS_DIR / "vik" / "vik_QGIS.xml"
BATLOW = dfb.COLOR_MAPS_DIR / "batlow" / "batlow_QGIS.xml"
BATLOW_S = dfb.COLOR_MAPS_DIR / "batlow" / "CategoricalPalettes" / "batlowS_QGIS.xml"
HAWAII_S = dfb.COLOR_MAPS_DIR / "hawaii" / "CategoricalPalettes" / "hawaiiS_QGIS.xml"


class TestColorMapsDialog(unittest.TestCase):
    def setUp(self):
        # a style of its own, in memory: the user's default style is left alone
        self.style = QgsStyle()
        self.style.createMemoryDatabase()

        # vik installed from an earlier version (other colours), batlow up to date
        old_vik = load_ramp_from_xml(VIK)
        old_vik.setColor1(QColor(0, 0, 0))
        self._add_plugin_ramp("vik", old_vik)
        self._add_plugin_ramp("batlow", load_ramp_from_xml(BATLOW))
        # batlowS: categorical palette installed continuous, as up to 3.0.0
        self._add_plugin_ramp("batlowS", load_ramp_from_xml(BATLOW_S))
        self.style.addFavorite(RAMP, "vik")
        # naviaW: installed by the plugin, removed from Scientific colour maps 9
        self._add_plugin_ramp("naviaW", QgsGradientColorRamp(QColor(0, 0, 0), QColor(255, 255, 255)))
        # acton: the user's own ramp (no plugin tag)
        self.style.addColorRamp("acton", QgsGradientColorRamp(QColor(1, 2, 3), QColor(4, 5, 6)), True)

        self.dialog = dfb.ColorRampBrowserDialog()
        self.dialog.style = self.style
        self.dialog._confirm = lambda title, msg_parts: True  # answer OK, no message box
        self.dialog.load_xml_files()

    def tearDown(self):
        self.dialog.close()
        self.dialog.deleteLater()

    def _add_plugin_ramp(self, name, ramp):
        self.assertTrue(self.style.addColorRamp(name, ramp, True))
        self.style.tagSymbol(RAMP, name, [TAG_NAME])

    def _items(self):
        return {item.text(0): item for item in self.dialog._get_file_items()}

    def test_listing(self):
        items = self._items()
        self.assertTrue({"batlowO", "delphi", "ston"} <= set(items))  # new in version 9
        self.assertEqual(items["vik"].checkState(0), Qt.CheckState.Checked)
        self.assertEqual(items["batlow"].checkState(0), Qt.CheckState.Checked)
        self.assertEqual(items["delphi"].checkState(0), Qt.CheckState.Unchecked)
        self.assertTrue(items["acton"].isDisabled())  # name used by the user's own ramp

        # update available: vik (colours) and batlowS (now discrete)
        self.assertEqual(set(self.dialog.outdated_ramps), {"vik", "batlowS"})
        self.assertNotEqual(items["vik"].text(4), "")
        self.assertEqual(items["batlow"].text(4), "")
        self.assertFalse(self.dialog.update_btn.isHidden())
        self.assertTrue(self.dialog.update_btn.isEnabled())

        # no longer in version 9: naviaW, in a category of its own
        obsolete = self.dialog.category_items[dfb.OBSOLETE]
        self.assertEqual([obsolete.child(i).text(0) for i in range(obsolete.childCount())], ["naviaW"])
        self.assertEqual(items["naviaW"].checkState(0), Qt.CheckState.Checked)

    def test_update(self):
        # disabled while ticks are changed
        self._items()["delphi"].setCheckState(0, Qt.CheckState.Checked)
        self.assertFalse(self.dialog.update_btn.isEnabled())
        self.dialog.restore_selection()
        self.assertTrue(self.dialog.update_btn.isEnabled())

        self.dialog.update_outdated()
        self.assertTrue(same_ramp(self.style.colorRamp("vik"), load_ramp_from_xml(VIK)))
        self.assertIn(TAG_NAME, self.style.tagsOfSymbol(RAMP, "vik"))  # still a plugin ramp
        self.assertIn("vik", self.style.symbolsOfFavorite(RAMP))  # favourite kept
        self.assertTrue(self.style.colorRamp("batlowS").isDiscrete())
        self.assertIn(TAG_NAME, self.style.tagsOfSymbol(RAMP, "batlowS"))
        self.assertEqual(self.dialog.outdated_ramps, {})
        self.assertTrue(self.dialog.update_btn.isHidden())

    def test_remove_obsolete(self):
        item = self._items()["naviaW"]
        item.setCheckState(0, Qt.CheckState.Unchecked)
        self.assertEqual(self.dialog.get_pending_changes(), ([], ["naviaW"]))
        self.dialog.apply_changes()
        self.assertNotIn("naviaW", self.style.colorRampNames())
        self.assertNotIn(dfb.OBSOLETE, self.dialog.category_items)

    def test_obsolete_never_installed_again(self):
        item = self._items()["naviaW"]
        item.setCheckState(0, Qt.CheckState.Unchecked)
        item.setCheckState(0, Qt.CheckState.Checked)
        self.assertEqual(self.dialog.get_pending_changes(), ([], []))

    def test_install(self):
        self._items()["delphi"].setCheckState(0, Qt.CheckState.Checked)
        self.dialog.apply_changes()
        self.assertIn("delphi", self.style.colorRampNames())
        self.assertIn(TAG_NAME, self.style.tagsOfSymbol(RAMP, "delphi"))
        self.assertNotIn("delphi", self.style.symbolsOfFavorite(RAMP))
        self.assertTrue(same_ramp(self.style.colorRamp("delphi"), load_ramp_from_xml(
            dfb.COLOR_MAPS_DIR / "delphi" / "delphi_QGIS.xml"
        )))

    def test_install_categorical(self):
        """A categorical palette is installed discrete: no blend of two of its colours."""
        self._items()["hawaiiS"].setCheckState(0, Qt.CheckState.Checked)
        self.dialog.apply_changes()
        ramp = self.style.colorRamp("hawaiiS")
        self.assertTrue(ramp.isDiscrete())
        self.assertTrue(same_ramp(ramp, load_shipped_ramp(HAWAII_S)))
        self.assertIn(TAG_NAME, self.style.tagsOfSymbol(RAMP, "hawaiiS"))
        self.assertNotIn("hawaiiS", self.style.symbolsOfFavorite(RAMP))
        self.assertNotIn("hawaiiS", self.dialog.outdated_ramps)
        # every colour it gives is one of the palette
        palette = {ramp.color1().name()} | {stop.color.name() for stop in ramp.stops()} | {ramp.color2().name()}
        for i in range(7):
            self.assertIn(ramp.color(i / 6).name(), palette)

    def test_smart_group(self):
        """The smart group of version 8 is replaced by the one of version 9."""
        self.style.addSmartgroup(OLD_SMART_GROUP_NAMES[0], "AND", [TAG_NAME], [], [], [])
        sync_smart_group(self.style)
        names = self.style.smartgroupNames()
        self.assertIn(SMART_GROUP_NAME, names)
        self.assertNotIn(OLD_SMART_GROUP_NAMES[0], names)


if __name__ == "__main__":
    unittest.main()
