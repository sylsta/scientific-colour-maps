# Contributing

The source code is on [GitLab Huma-Num](https://gitlab.huma-num.fr/sthery/scientific-colour-maps),
mirrored on [GitHub](https://github.com/sylsta/scientific-colour-maps), where problems are
[reported](https://github.com/sylsta/scientific-colour-maps/issues). Please follow the
[code of conduct](https://github.com/sylsta/scientific-colour-maps/blob/main/CODE_OF_CONDUCT.md).

## Repository layout

| Path | Content |
|---|---|
| `scientific_color_maps/` | the plugin: `plugin_main.py`, `gui/` (plugin window, settings page), `toolbelt/` (style synchronisation, colour ramp comparison, settings, log) |
| `scientific_color_maps/resources/ScientificColourMaps9/` | the whole release of the Scientific colour maps, as published by Fabio Crameri; the plugin zip only takes the QGIS, SVG, TXT and PDF files |
| `scientific_color_maps/resources/i18n/` | translations (`.ts` sources, compiled `.qm` files) |
| `tests/unit/` | tests that need no QGIS |
| `tests/qgis/` | tests that need QGIS |
| `help/` | this documentation (MkDocs) |
| `scripts/` | changelog, translation profile and upload to plugins.qgis.org |

## Compatibility

The plugin runs on QGIS 3 (Qt5) and QGIS 4 (Qt6): write Qt enums in full
(`Qt.ItemDataRole.UserRole`, `QMessageBox.StandardButton.Ok`), use `exec()` rather than `exec_()`,
and only use QGIS functions that exist from QGIS 3.40.

## Tests

```bash
python3 -m pip install -U -r requirements/testing.txt
make test         # unit tests, no QGIS needed
make test-qgis    # from a Python environment with QGIS
```

The GitLab CI runs the unit tests, and the QGIS tests in QGIS 3.40 (Qt5) and QGIS 4 (Qt6), on every
push and merge request.

## Translations

The interface is translated in `scientific_color_maps/resources/i18n/` (Qt Linguist tools needed, for
example `sudo apt install qttools5-dev-tools`):

```bash
python3 scripts/generate_translation_profile.py
cd scientific_color_maps/resources/i18n
pylupdate5 -noobsolete plugin_translation.pro   # update the .ts files from the code
linguist plugin_translation_fr.ts               # translate
lrelease plugin_translation_*.ts                # compile the .qm files, shipped with the plugin
```

## Documentation

The documentation is written in Markdown in `help/`, one file per page and per language
(`install.en.md`, `install.fr.md`…; English is used when a translation is missing), and built with
MkDocs:

```bash
python3 -m pip install -U -r requirements/documentation.txt
make docs         # build in site/, stops on any warning
make docs-serve   # preview on http://127.0.0.1:8000
```

Read the Docs publishes it from the GitHub mirror at each push on `main`.

## Changelog and releases

Changes are written in `CHANGELOG.md` (`Added:`, `Changed:`, `Fixed:` lines in a `## X.Y.Z - date`
section), then copied into `metadata.txt` by `make changelog`. The release procedure is in
[PUBLISH.md](https://github.com/sylsta/scientific-colour-maps/blob/main/PUBLISH.md) (in French).
