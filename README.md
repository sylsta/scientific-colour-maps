<p align="center">
  <img src="scientific_color_maps/resources/images/icon.png" alt="Scientific Color Maps" width="96">
</p>

<h1 align="center">Scientific Color Maps</h1>

<p align="center">
  <strong>The Scientific colour maps of Fabio Crameri in the Style Manager of QGIS 3 and 4</strong>
</p>

<p align="center">
  <a href="https://plugins.qgis.org/plugins/scientific_color_maps/"><img alt="QGIS.org" src="https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fplugins.qgis.org%2Fplugins%2Fscientific_color_maps%2Fjson&query=%24.latest_version&label=QGIS.org&color=4c1&logo=qgis&logoColor=white"></a>
  <a href="https://plugins.qgis.org/plugins/scientific_color_maps/#plugin-versions"><img alt="Downloads" src="https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fplugins.qgis.org%2Fplugins%2Fscientific_color_maps%2Fjson&query=%24.downloads&label=Downloads&color=4c1"></a>
  <a href="https://plugins.qgis.org/plugins/scientific_color_maps/#plugin-versions"><img alt="QGIS minimum version" src="https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fplugins.qgis.org%2Fplugins%2Fscientific_color_maps%2Fjson&query=%24.versions%5B0%5D.qgis_min&label=QGIS&prefix=%E2%89%A5%20&color=589632"></a>
  <img alt="Platforms" src="https://img.shields.io/badge/platform-Linux%20%7C%20Windows%20%7C%20macOS-lightgrey">
  <a href="LICENSE"><img alt="Licence" src="https://img.shields.io/badge/license-GPL--2.0--or--later-blue"></a>
  <a href="https://doi.org/10.5281/zenodo.1243862"><img alt="Scientific colour maps DOI" src="https://img.shields.io/badge/colour%20maps%20DOI-10.5281%2Fzenodo.1243862-blue"></a>
  <br>
  <a href="https://gitlab.huma-num.fr/sthery/scientific-colour-maps/-/pipelines?ref=main"><img alt="CI" src="https://img.shields.io/gitlab/pipeline-status/sthery%2Fscientific-colour-maps?gitlab_url=https%3A%2F%2Fgitlab.huma-num.fr&branch=main&logo=gitlab&label=CI"></a>
  <a href="https://gitlab.huma-num.fr/sthery/scientific-colour-maps/-/pipelines?ref=main"><img alt="Coverage" src="https://img.shields.io/gitlab/pipeline-coverage/sthery%2Fscientific-colour-maps?gitlab_url=https%3A%2F%2Fgitlab.huma-num.fr&branch=main&job_name=test%3Aunit&label=coverage"></a>
  <a href="https://scientific-colour-maps.readthedocs.io/"><img alt="Documentation" src="https://img.shields.io/readthedocs/scientific-colour-maps?label=docs&logo=readthedocs&logoColor=white"></a>
  <a href="https://github.com/sylsta/scientific-colour-maps/commits/main"><img alt="Last commit" src="https://img.shields.io/github/last-commit/sylsta/scientific-colour-maps/main"></a>
</p>

<p align="center">
  <a href="https://scientific-colour-maps.readthedocs.io/">Documentation</a> ·
  <a href="https://scientific-colour-maps.readthedocs.io/install/">Installation</a> ·
  <a href="https://github.com/sylsta/scientific-colour-maps/issues">Report a bug</a> ·
  <a href="#how-to-cite">How to cite</a>
</p>

<p align="center">
  <img src="help/assets/batlow.svg" alt="batlow" width="150">
  <img src="help/assets/vik.svg" alt="vik" width="150">
  <img src="help/assets/oleron.svg" alt="oleron" width="150">
  <img src="help/assets/romaO.svg" alt="romaO" width="150">
  <img src="help/assets/batlowS.svg" alt="batlowS" width="150">
</p>

Adds the [Scientific colour maps](https://www.fabiocrameri.ch/colourmaps/) of Fabio Crameri to the QGIS Style Manager. They are perceptually uniform, perceptually ordered, readable by people with colour-vision deficiency and in black and white: unlike common colour maps (rainbow, jet…), they do not distort the data.

Version 3 of the plugin ships **Scientific colour maps 9** (November 2026): 42 colour maps (sequential, diverging, multi-sequential and cyclic) and 21 categorical palettes.

The documentation is available in English, العربية, Ελληνικά, Español, Français, Italiano, Português, Русский and 中文.

### Features

- A window (menu *Plugins → Scientific Color Maps*, or the toolbar button) lists the colour maps with a preview: tick them to install them in the Style Manager, untick them to remove them.
- The installed colour maps are tagged `Sci.color.maps` and grouped in the *Scientific Color Maps v9* smart group of the Style Manager; they can be used in the symbology of raster and vector layers.
- The categorical palettes are installed as discrete colour ramps: each class takes one of the colours of the palette, never a blend of two.
- The plugin only manages the colour maps it installed: a colour ramp of the same name that comes from elsewhere is never replaced nor removed.
- Colour maps installed from an earlier version whose colours changed are marked *Update available*, and can be updated in one click; those that are no longer part of the Scientific colour maps are listed so that they can be removed.
- Interface in English, Arabic, Chinese, French, Greek, Italian, Portuguese, Russian and Spanish.

Works with QGIS 3.40 to 4.x (Qt5 and Qt6).

### Installation

From QGIS: *Plugins → Manage and Install Plugins*, search for *Scientific Color Maps*. The plugin is published on the [QGIS plugins repository](https://plugins.qgis.org/plugins/scientific_color_maps/).

A zip of each version is also attached to the [releases](https://github.com/sylsta/scientific-colour-maps/releases): *Plugins → Manage and Install Plugins → Install from ZIP*.

### How to cite

When you use the Scientific colour maps in a publication, please cite them:

> Crameri, F. (2018). Scientific colour maps. Zenodo. <https://doi.org/10.5281/zenodo.1243862>
>
> Crameri, F. (2018), Geodynamic diagnostics, scientific visualisation and StagLab 3.0, Geosci. Model Dev., 11, 2541-2562, <https://doi.org/10.5194/gmd-11-2541-2018>
>
> Crameri, F., G.E. Shephard, and P.J. Heron (2020), The misuse of colour in science communication, Nature Communications, 11, 5444, <https://doi.org/10.1038/s41467-020-19160-7>

To cite the plugin itself:

> Sylvain Théry, « Scientific Color Maps »: a QGIS 3/4 plugin that adds the Scientific colour maps of Fabio Crameri to the Style Manager. <https://github.com/sylsta/scientific-colour-maps>

### Credits and licence

- The plugin: GNU General Public License v2 or later (see [LICENSE](LICENSE)), Sylvain Théry - CNRS - UMR 5281 ART-Dev.
- The Scientific colour maps: MIT License, Copyright (c) 2026 Fabio Crameri (see `scientific_color_maps/resources/ScientificColourMaps9/+LICENCE.pdf`). The whole release of the colour maps is kept in this repository as published by its author; the plugin zip only takes the files the plugin uses.

Thanks to Mélina M. for introducing me to Fabio Crameri's work during our fieldwork in Cairo.

Please report any bug or functionality you would like to be implemented.

### Development

[![Interface languages](https://img.shields.io/badge/interface-9%20languages-informational)](scientific_color_maps/resources/i18n)
[![Tested in](https://img.shields.io/badge/tested%20in-QGIS%203.40%20(Qt5)%20%7C%20QGIS%204%20(Qt6)-589632)](.gitlab-ci.yml)

The project follows the [Oslandia QGIS plugin template](https://oslandia.gitlab.io/qgis/template-qgis-plugin/): the plugin code lives in the [`scientific_color_maps/`](scientific_color_maps) folder.

- Report a problem: [issues](https://github.com/sylsta/scientific-colour-maps/issues), or the *Report an issue* button of the plugin settings page, which fills in your QGIS and plugin versions.
- Changes are listed in [CHANGELOG.md](CHANGELOG.md); the release procedure is in [PUBLISH.md](PUBLISH.md) (in French).
- The development repository is on [GitLab Huma-Num](https://gitlab.huma-num.fr/sthery/scientific-colour-maps); GitHub is a mirror.
