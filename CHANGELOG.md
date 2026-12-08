# CHANGELOG

The format is based on [Keep a Changelog](https://keepachangelog.com/), and this project adheres to [Semantic Versioning](https://semver.org/).

Before tagging a release, add a `## X.Y.Z - YYYY-MM-DD` section, then run `make changelog`: it copies this file, with the dates, into the `changelog` of `metadata.txt`. Inside a section, write `Added:`, `Changed:`, `Fixed:`… lines, not `###` headings.

<!-- the documentation (help/changelog.en.md) includes this file between the two markers -->
<!-- --8<-- [start:changelog] -->
## 3.0.0 - 2026-12-08

Added:

- Scientific colour maps version 9 (Fabio Crameri, 18.11.2026, https://doi.org/10.5281/zenodo.1243862), with three new colour maps: batlowO, delphi and ston
- "Update available": a colour map installed from an earlier version whose colours changed in version 9 is marked in the new "Status" column, and an "Update N palette(s)" button replaces them. Their tags and favourite state are kept, and layers already styled with them keep their colours
- "No longer in version 9": the colour maps installed by the plugin that are no longer part of Scientific colour maps (naviaW and naviaWS) are listed in a category of their own, so that they can be removed
- Tests of the colour maps dialog in QGIS (install, update, removal, smart group), run in QGIS 3.40 (Qt5) and QGIS 4 (Qt6)
- Documentation on Read the Docs (https://scientific-colour-maps.readthedocs.io/) in 9 languages (English, Arabic, Chinese, French, Greek, Italian, Portuguese, Russian, Spanish): installation, the plugin window, choosing a colour map, troubleshooting, changelog, contributing. It replaces the Sphinx template of `docs/`

Changed:

- The plugin is named "Scientific Color Maps", without a version number (formerly "Scientific Color Maps V8"); the smart group of the Style Manager is named "Scientific Color Maps v9", and the "Scientific Color Maps v8" smart group is removed
- The colour maps folder is no longer a saved setting: once saved by the settings page, it kept pointing to the version 8 folder
- The whole Scientific colour maps 9 release is kept in the repository, but the zip only takes what the plugin uses (QGIS colour ramps, SVG previews, TXT colour tables, PDFs): about 14 MB
- The description of the plugin in the Plugin Manager is rewritten and translated: QGIS shows it in its own language (English, Arabic, Chinese, French, Greek, Italian, Portuguese, Russian, Spanish), with the link to the documentation in that language. The English text no longer runs the nine languages together, and no longer says "QGIS 3.x": the plugin also works with QGIS 4
- New square icon, readable in the toolbar and the Plugin Manager (bars of batlow, vik and batlowS colours); it replaces the wide logo
- *Plugins → Scientific Color Maps → Help*, *Help → Plugins → Scientific Color Maps - Documentation* and the *Help* button of the settings page open the documentation on Read the Docs, in the language of QGIS when it is translated (English otherwise); the *Help* button of the plugin window still opens the website of the Scientific colour maps
- Releases are published by the CI (`make release` only pushes the tag, see `PUBLISH.md`): GitLab runs the tests in QGIS 3.40 (Qt5) and QGIS 4 (Qt6), builds the zip and runs the security scan of plugins.qgis.org on it, then copies the tag to GitHub, where a workflow creates the GitHub release and uploads the zip to plugins.qgis.org. The GitHub mirror only receives the branches, and the tags of releases that passed these checks

Fixed:

- The Greek translation files named `gr`, replaced by `el` in 2.0, were back in the repository
- The "Report an issue" button opened an empty GitHub form: the issue template it asks for (`10_bug_report.yml`, with the system, QGIS and plugin versions filled in) did not exist
- Reloading the plugin without restarting QGIS installed its translation a second time: it is removed when the plugin is unloaded
- The environment variables of the settings (`QGIS_SCIENTIFIC_COLOR_MAPS_DEBUG_MODE`) are named in upper case, as the plugin reads them
- QGIS profile files (`gui/*.db`) are no longer in the repository
- The categorical palettes (batlowS, hawaiiS…) are installed as discrete colour ramps: their files declare a continuous gradient, so QGIS gave classes blends of two neighbouring colours that are not in the palette. Those installed by an earlier version are marked "Update available". The files of Scientific colour maps are left as they are
- The plugin window is deleted when the plugin is unloaded, so that reloading the plugin no longer leaves a window in memory
- QGIS 3 built with Qt6 refused to install the plugin: `supportsQt6=True` is now declared in `metadata.txt`

## 2.0.1 - 2026-11-25

Fixed:

- Version 2.0 was blocked by the security scan of plugins.qgis.org: two `assert` statements (Bandit B101), in a block of `__about__.py` that only runs when the file is executed on its own. The block is removed

## 2.0 - 2026-11-25

Added:

- QGIS 4 (Qt6) support: the plugin works with QGIS 3.40 to 4.x
- Toolbar button with the plugin icon
- A "Scientific Color Maps v8" smart group in the Style Manager lists the colour maps installed by the plugin. It follows the installed colour maps, and is removed, with the plugin tag, when none is left
- Installation and removal errors are shown to the user and written to the QGIS log

Changed:

- The plugin only manages the colour maps it installed itself (tag `Sci.color.maps`): a colour ramp of the same name that comes from elsewhere is shown as a conflict, and is never replaced nor removed
- Installed colour maps are no longer marked as favourites
- The dialogs use the colours of the QGIS theme instead of fixed colours, so they are readable with a dark theme
- The repository and issue tracker links point to GitHub (https://github.com/sylsta/scientific-colour-maps)
- `make release` builds the zip and publishes it as a GitHub release

Fixed:

- The list of colour maps is reloaded when the dialog is opened again
- Sorting: a row no longer moves when it is ticked, and sizes are sorted as numbers
- The "Report an issue" button opened a wrong address (missing `/`)
- Texts that were not translated in the dialog and the settings page; Greek uses the `el` language code instead of `gr`
- Arabic and Greek descriptions in the Plugin Manager

## 1.1 - 2026-04-23

Changed:

- Code cleaned up according to flake8

## 1.0 - 2026-03-05

- First release
<!-- --8<-- [end:changelog] -->
