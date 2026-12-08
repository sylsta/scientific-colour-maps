---
hide:
  - navigation
---

# Scientific Color Maps

**Scientific Color Maps** est une extension QGIS qui ajoute au gestionnaire de styles de QGIS les
[Scientific colour maps](https://www.fabiocrameri.ch/colourmaps/) de Fabio Crameri, pour les utiliser
dans la symbologie de toute couche raster ou vecteur.

Les Scientific colour maps sont **perceptuellement uniformes** (des écarts égaux dans les données sont
vus comme des écarts égaux de couleur), **perceptuellement ordonnées**, **lisibles par les personnes
ayant un trouble de la vision des couleurs** et **lisibles en noir et blanc**. Contrairement aux
palettes arc-en-ciel ou jet, elles ne créent pas de motifs absents des données et n'en cachent pas.

[Installer](install.md){ .md-button .md-button--primary }
[Utiliser l'extension](usage/window.md){ .md-button }

![Les Scientific colour maps, version 9](assets/ScientificColourMaps9-FabioCrameri.png)

*Scientific colour maps 9 – Fabio Crameri, licence MIT.*

## Ce qu'elle apporte à QGIS

La version 3 de l'extension contient les **Scientific colour maps 9** (novembre 2026) :

| Classe | Palettes |
|---|---|
| Séquentielles | 21 : batlow, batlowW, batlowK, glasgow, lipari, navia, hawaii, buda, imola, oslo, grayC, nuuk, devon, lajolla, bamako, davos, bilbao, lapaz, acton, turku, tokyo |
| Divergentes | 12 : broc, cork, vik, lisbon, tofino, berlin, bam, roma, delphi, vanimo, managua, ston |
| Multi-séquentielles | 3 : oleron, bukavu, fes |
| Cycliques | 6 : batlowO, romaO, bamO, brocO, corkO, vikO |
| Catégorielles | 21 palettes de couleurs distinctes, nommées d'après les palettes séquentielles avec un `S` : batlowS, hawaiiS… |

[Choisir une palette](usage/choose.md) explique quelle classe convient à quelles données.

## Principales fonctions

- Une fenêtre liste les palettes avec un aperçu : cochez-les pour les installer dans le gestionnaire
  de styles, décochez-les pour les retirer.
- Les palettes installées portent l'étiquette `Sci.color.maps` et sont réunies dans le groupe
  intelligent *Scientific Color Maps v9* du gestionnaire de styles.
- L'extension ne gère que les palettes qu'elle a installées : une rampe de couleurs du même nom venue
  d'ailleurs n'est jamais remplacée ni supprimée.
- Après une mise à jour, les palettes dont les couleurs ont changé sont signalées
  *Mise à jour disponible* et se mettent à jour en un clic ; celles qui ne font plus partie des
  Scientific colour maps peuvent être retirées.
- QGIS 3.40 à 4.x ; interface en français, anglais, arabe, chinois, espagnol, grec, italien,
  portugais et russe.

## Citer les palettes

Si vous utilisez les Scientific colour maps dans une publication, merci de les citer :

- Crameri, F. (2018). Scientific colour maps. Zenodo. <https://doi.org/10.5281/zenodo.1243862>
- Crameri, F. (2018), Geodynamic diagnostics, scientific visualisation and StagLab 3.0,
  *Geosci. Model Dev.*, 11, 2541-2562, <https://doi.org/10.5194/gmd-11-2541-2018>
- Crameri, F., G.E. Shephard, and P.J. Heron (2020), The misuse of colour in science communication,
  *Nature Communications*, 11, 5444, <https://doi.org/10.1038/s41467-020-19160-7>

## Licence et crédits

- L'extension : licence GNU GPL v2 – Sylvain Théry, CNRS, UMR 5281 ART-Dev.
- Les Scientific colour maps : licence MIT – Copyright © 2026 Fabio Crameri.
- Code source : [GitLab Huma-Num](https://gitlab.huma-num.fr/sthery/scientific-colour-maps), en miroir
  sur [GitHub](https://github.com/sylsta/scientific-colour-maps), où l'on peut
  [signaler un problème](https://github.com/sylsta/scientific-colour-maps/issues).
