# CHANGELOG

The format is based on [Keep a Changelog](https://keepachangelog.com/), and this project adheres to [Semantic Versioning](https://semver.org/).

Before tagging a release, add a `## X.Y.Z - YYYY-MM-DD` section, then run `make changelog`: it copies this file, with the dates, into the `changelog` of `metadata.txt`. Inside a section, write `Added:`, `Changed:`, `Fixed:`… lines, not `###` headings.

<!-- the documentation (docs/development/history.md) includes this file between the two markers -->
<!-- --8<-- [start:changelog] -->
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
