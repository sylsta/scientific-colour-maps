---
hide:
  - navigation
---

# Scientific Color Maps

**Scientific Color Maps** is a QGIS plugin that adds the
[Scientific colour maps](https://www.fabiocrameri.ch/colourmaps/) of Fabio Crameri to the QGIS
Style Manager, so that they can be used in the symbology of any raster or vector layer.

The Scientific colour maps are **perceptually uniform** (equal steps in the data are seen as equal
steps in colour), **perceptually ordered**, **readable by people with colour-vision deficiency** and
**readable in black and white**. Unlike the rainbow or jet colour maps, they do not create features
that are not in the data, nor hide those that are.

[Install](install.md){ .md-button .md-button--primary }
[Use the plugin](usage/window.md){ .md-button }

![The Scientific colour maps, version 9](assets/ScientificColourMaps9-FabioCrameri.png)

*Scientific colour maps 9 – Fabio Crameri, MIT License.*

## What it brings to QGIS

Version 3 of the plugin ships **Scientific colour maps 9** (November 2026):

| Class | Colour maps |
|---|---|
| Sequential | 21: batlow, batlowW, batlowK, glasgow, lipari, navia, hawaii, buda, imola, oslo, grayC, nuuk, devon, lajolla, bamako, davos, bilbao, lapaz, acton, turku, tokyo |
| Diverging | 12: broc, cork, vik, lisbon, tofino, berlin, bam, roma, delphi, vanimo, managua, ston |
| Multi-sequential | 3: oleron, bukavu, fes |
| Cyclic | 6: batlowO, romaO, bamO, brocO, corkO, vikO |
| Categorical | 21 palettes of distinct colours, named after the sequential colour maps with an `S`: batlowS, hawaiiS… |

[Choosing a colour map](usage/choose.md) explains which class fits which data.

## Main features

- A window lists the colour maps with a preview: tick them to install them in the Style Manager,
  untick them to remove them.
- The installed colour maps are tagged `Sci.color.maps` and gathered in the
  *Scientific Color Maps v9* smart group of the Style Manager.
- The plugin only manages the colour maps it installed: a colour ramp of the same name that comes
  from elsewhere is never replaced nor removed.
- After an upgrade, the colour maps whose colours changed are marked *Update available* and are
  updated in one click; those that are no longer part of the Scientific colour maps can be removed.
- QGIS 3.40 to 4.x; interface in English, Arabic, Chinese, French, Greek, Italian, Portuguese,
  Russian and Spanish.

## Citing the colour maps

When you use the Scientific colour maps in a publication, please cite them:

- Crameri, F. (2018). Scientific colour maps. Zenodo. <https://doi.org/10.5281/zenodo.1243862>
- Crameri, F. (2018), Geodynamic diagnostics, scientific visualisation and StagLab 3.0,
  *Geosci. Model Dev.*, 11, 2541-2562, <https://doi.org/10.5194/gmd-11-2541-2018>
- Crameri, F., G.E. Shephard, and P.J. Heron (2020), The misuse of colour in science communication,
  *Nature Communications*, 11, 5444, <https://doi.org/10.1038/s41467-020-19160-7>

## Licence and credits

- The plugin: GNU General Public License v2 – Sylvain Théry, CNRS, UMR 5281 ART-Dev.
- The Scientific colour maps: MIT License – Copyright © 2026 Fabio Crameri.
- Source code: [GitLab Huma-Num](https://gitlab.huma-num.fr/sthery/scientific-colour-maps), mirrored on
  [GitHub](https://github.com/sylsta/scientific-colour-maps), where problems can be
  [reported](https://github.com/sylsta/scientific-colour-maps/issues).
