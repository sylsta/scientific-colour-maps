# Troubleshooting

## A colour map is greyed out: "Name already used"

Your Style Manager already has a colour ramp of that name, which the plugin did not install. The
plugin leaves it untouched. See [Name already used](usage/window.md#name-already-used).

## My layers did not change after "Update"

This is expected: a layer keeps its own copy of the colour ramp it was styled with. Choose the colour
map again in the symbology of the layer to use the colours of version 9.

## The colour maps are not in another QGIS profile

The colour maps are installed in the Style Manager of the current QGIS profile. Open the plugin
window in the other profile and install them there too.

## A colour map does not appear in the plugin window

The window lists the colour maps of Scientific colour maps 9 shipped with the plugin. Colour maps
installed by an earlier version and removed since (naviaW, naviaWS) appear under
*No longer in version 9*. If the list is empty and the status line says *Directory not found*, the
installation of the plugin is incomplete: reinstall it.

## Messages and errors

When a colour map cannot be installed, updated or removed, a message lists the failures. The details
are also written in the QGIS log panel: *View → Panels → Log Messages*, tab
*Scientific Color Maps V9*. The *Debug mode* of the [settings](usage/window.md#settings) adds more
messages there.

## Reporting a problem

Use the *Report an issue* button of the settings page: it opens a new issue on
[GitHub](https://github.com/sylsta/scientific-colour-maps/issues) with your system, QGIS and plugin
versions filled in. Describe what you did, what you expected and what happened, and paste the
messages of the log panel.

Questions about the colour maps themselves (their colours, a new colour map) are for their author:
<https://www.fabiocrameri.ch/colourmaps/>.
