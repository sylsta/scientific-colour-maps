# The plugin window

Open it with *Plugins → Scientific Color Maps V9 → Browse XML Color Maps*, or with the button of the
plugin toolbar.

## The list of colour maps

The colour maps are sorted into categories:

- **General**: the continuous colour maps (batlow, vik, romaO…);
- **Categorical Palettes**: the palettes of distinct colours (batlowS, hawaiiS…);
- **No longer in version 9**: only shown if colour maps installed by an earlier version of the plugin
  are no longer part of the Scientific colour maps.

| Column | Content |
|---|---|
| Color Ramp | name of the colour map, with its tick box: ticked = installed |
| Preview | the colours of the colour map |
| Palette | the family it belongs to (`batlow` for batlowS, for example) |
| Size | size of its file |
| Status | *Update available*, *No longer in version 9* or *Name already used* (see below) |

Click a column header to sort the list. The badge at the top right gives the number of installed
colour maps, and the line under the list the number of colour maps available.

## Installing and removing colour maps

1. Tick the colour maps to install, untick those to remove. Ticking a category ticks all its colour
   maps.
2. Click **Apply Changes**, check the list of changes and confirm.

The installed colour maps are added to the QGIS Style Manager, tagged `Sci.color.maps` and gathered in
the **Scientific Color Maps v9** smart group. They are not added to your favourites.

The buttons under the list help with the ticks:

- **Select All** / **Select None**: tick or untick every colour map;
- **Restore**: back to the colour maps actually installed, without applying anything;
- **Style Manager**: opens the QGIS Style Manager;
- **Help**: opens the website of the Scientific colour maps.

## Update available

When a colour map installed by an earlier version of the plugin differs from the one of Scientific
colour maps 9 (vik, cork, roma… were refined in version 9), its status is **Update available**, the
preview shows the new colours and an **Update N palette(s)** button appears next to *Apply Changes*.

Click it and confirm: the installed colour maps are replaced by the new ones. Their tags and
favourite state are kept. Layers already styled with these colour maps keep their colours: apply the
colour map again in their symbology to use the new ones.

The button is disabled while ticks have been changed: apply them, or click *Restore*, first.

## No longer in version 9

Colour maps installed by an earlier version of the plugin that are no longer part of the Scientific
colour maps (naviaW and naviaWS, removed in version 9) are listed in this category, ticked, with a
preview drawn from the installed colour ramp. To remove them, untick them and click *Apply Changes*.
They cannot be installed again.

## Name already used

A greyed-out colour map has the name of a colour ramp of your Style Manager that the plugin did not
install (one you imported or created yourself). The plugin never replaces nor removes it. To install
the Scientific colour map instead, rename or remove your colour ramp in the Style Manager, then open
the plugin window again.

## Using the colour maps in QGIS

Once installed, the colour maps are in the colour ramp lists of QGIS, like the built-in ones:

- **Raster**: *Layer Properties → Symbology*, render type *Singleband pseudocolor*, then choose the
  colour map in *Color ramp*;
- **Vector**: *Layer Properties → Symbology*, *Graduated* (continuous colour maps) or *Categorized*
  (categorical palettes), then *Color ramp*;
- **Style Manager**: the *Scientific Color Maps v9* smart group lists them all.

*Invert Color Ramp*, in the colour ramp menu, reverses a colour map.

## Settings

*Plugins → Scientific Color Maps V9 → Settings* (or *Settings → Options… → Scientific Color Maps V9*)
opens the settings page:

- **Debug mode**: writes more messages in the QGIS log panel (tab *Scientific Color Maps V9*);
- **Report an issue**: opens a new issue on GitHub, with your system, QGIS and plugin versions filled
  in;
- **Reset settings to factory defaults**.
