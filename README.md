# Scientific Color Maps for QGIS

A QGIS plugin that adds the [Scientific colour maps](https://www.fabiocrameri.ch/colourmaps/) of Fabio Crameri to the QGIS Style Manager.

The Scientific colour maps are perceptually uniform, perceptually ordered, readable by people with colour-vision deficiency and in black and white. Their use prevents the visual distortion of the data that common colour maps (rainbow, jet…) introduce.

Version 3 of the plugin ships **Scientific colour maps 9** (November 2026): 42 colour maps (sequential, diverging, multi-sequential and cyclic) and 21 categorical palettes.

## Features

- A window (menu *Plugins → Scientific Color Maps V9*, or the toolbar button) lists the colour maps with a preview: tick them to install them in the Style Manager, untick them to remove them.
- The installed colour maps are tagged `Sci.color.maps` and grouped in the *Scientific Color Maps v9* smart group of the Style Manager.
- The plugin only manages the colour maps it installed: a colour ramp of the same name that comes from elsewhere is never replaced nor removed.
- Colour maps installed from an earlier version whose colours changed are marked *Update available*, and can be updated in one click; those that are no longer part of the Scientific colour maps are listed so that they can be removed.
- Interface in English, Arabic, Chinese, French, Greek, Italian, Portuguese, Russian and Spanish.

Works with QGIS 3.40 to 4.x (Qt5 and Qt6).

**Documentation** (9 languages): <https://scientific-colour-maps.readthedocs.io/>

## Installation

From QGIS: *Plugins → Manage and Install Plugins*, search for *Scientific Color Maps*. The plugin is published on the [QGIS plugins repository](https://plugins.qgis.org/plugins/scientific_color_maps/).

A zip of each version is also attached to the [releases](https://github.com/sylsta/scientific-colour-maps/releases): *Plugins → Manage and Install Plugins → Install from ZIP*.

## Citing the colour maps

When you use the Scientific colour maps in a publication, please cite them:

- Crameri, F. (2018). Scientific colour maps. Zenodo. https://doi.org/10.5281/zenodo.1243862
- Crameri, F. (2018), Geodynamic diagnostics, scientific visualisation and StagLab 3.0, Geosci. Model Dev., 11, 2541-2562, https://doi.org/10.5194/gmd-11-2541-2018
- Crameri, F., G.E. Shephard, and P.J. Heron (2020), The misuse of colour in science communication, Nature Communications, 11, 5444, https://doi.org/10.1038/s41467-020-19160-7

## Licence

- The plugin: GNU General Public License v2 (see [LICENSE](LICENSE)), Sylvain Théry - CNRS - UMR 5281 ART-Dev.
- The Scientific colour maps: MIT License, Copyright (c) 2026 Fabio Crameri (see `scientific_color_maps/resources/ScientificColourMaps9/+LICENCE.pdf`). The whole release of the colour maps is kept in this repository as published by its author; the plugin zip only takes the files the plugin uses.

## Contributing

- Report a problem: [issues](https://github.com/sylsta/scientific-colour-maps/issues), or the *Report an issue* button of the plugin settings page, which fills in your QGIS and plugin versions.
- Changes are listed in [CHANGELOG.md](CHANGELOG.md); the release procedure is in [PUBLISH.md](PUBLISH.md) (in French).
- The development repository is on [GitLab Huma-Num](https://gitlab.huma-num.fr/sthery/scientific-colour-maps); GitHub is a mirror.

Thanks to Mélina M. for introducing me to Fabio Crameri's work during our fieldwork in Cairo.
