# Installation

## Requirements

QGIS **3.40** or later, including **QGIS 4**. The plugin needs nothing else.

## From the QGIS plugin repository (recommended)

1. In QGIS, open *Plugins → Manage and Install Plugins…*
2. In *All*, search for **Scientific Color Maps**.
3. Click *Install Plugin*.

The plugin adds:

- the *Plugins → Scientific Color Maps V9* menu, with *Browse XML Color Maps* (the plugin window),
  *Settings* and *Help*;
- a toolbar with a button that opens the plugin window;
- a *Scientific Color Maps V9* page in *Settings → Options…*.

## From a zip file

A zip of each version is attached to the
[releases on GitHub](https://github.com/sylsta/scientific-colour-maps/releases). In QGIS, open
*Plugins → Manage and Install Plugins… → Install from ZIP*, choose the zip and click
*Install Plugin*.

## Upgrading from version 2 (Scientific colour maps 8)

The colour maps you installed with an earlier version stay in your Style Manager, and layers that
use them do not change. When you open the plugin window after the upgrade:

- the colour maps whose colours changed in version 9 are marked **Update available**: the
  *Update N palette(s)* button replaces them with the new colours (see
  [The plugin window](usage/window.md#update-available));
- **naviaW** and **naviaWS**, removed from the Scientific colour maps, are listed under
  **No longer in version 9**: untick them and apply to remove them;
- the *Scientific Color Maps v8* smart group of the Style Manager is replaced by
  *Scientific Color Maps v9*.

## Uninstalling

Before uninstalling, you can open the plugin window, click *Select None* then *Apply Changes* to
remove the installed colour maps from the Style Manager. Uninstalling the plugin
(*Plugins → Manage and Install Plugins… → Installed → Uninstall Plugin*) does not remove them:
they stay available as ordinary colour ramps.
