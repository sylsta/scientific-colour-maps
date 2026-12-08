---
hide:
  - navigation
---

# Scientific Color Maps

**Scientific Color Maps** es un complemento de QGIS que añade al gestor de estilos de QGIS los
[Scientific colour maps](https://www.fabiocrameri.ch/colourmaps/) de Fabio Crameri, para usarlos en la
simbología de cualquier capa ráster o vectorial.

Los Scientific colour maps son **perceptualmente uniformes** (pasos iguales en los datos se ven como
pasos iguales de color), **perceptualmente ordenados**, **legibles por personas con deficiencias en la
visión del color** y **legibles en blanco y negro**. A diferencia de los mapas de colores arcoíris o
jet, no crean rasgos que no están en los datos ni ocultan los que sí están.

[Instalar](install.md){ .md-button .md-button--primary }
[Usar el complemento](usage/window.md){ .md-button }

![Los Scientific colour maps, versión 9](assets/ScientificColourMaps9-FabioCrameri.png)

*Scientific colour maps 9 – Fabio Crameri, licencia MIT.*

## Lo que aporta a QGIS

La versión 3 del complemento incluye los **Scientific colour maps 9** (noviembre de 2026):

| Clase | Mapas de colores |
|---|---|
| Secuenciales | 21: batlow, batlowW, batlowK, glasgow, lipari, navia, hawaii, buda, imola, oslo, grayC, nuuk, devon, lajolla, bamako, davos, bilbao, lapaz, acton, turku, tokyo |
| Divergentes | 12: broc, cork, vik, lisbon, tofino, berlin, bam, roma, delphi, vanimo, managua, ston |
| Multisecuenciales | 3: oleron, bukavu, fes |
| Cíclicos | 6: batlowO, romaO, bamO, brocO, corkO, vikO |
| Categóricos | 21 paletas de colores distintos, con el nombre de los mapas secuenciales y una `S`: batlowS, hawaiiS… |

[Elegir un mapa de colores](usage/choose.md) explica qué clase conviene a qué datos.

## Funciones principales

- Una ventana muestra los mapas de colores con una vista previa: márquelos para instalarlos en el
  gestor de estilos, desmárquelos para quitarlos.
- Los mapas instalados llevan la etiqueta `Sci.color.maps` y se agrupan en el grupo inteligente
  *Scientific Color Maps v9* del gestor de estilos.
- El complemento solo gestiona los mapas que ha instalado: una rampa de color del mismo nombre que
  venga de otro lugar nunca se reemplaza ni se elimina.
- Tras una actualización, los mapas cuyos colores han cambiado se marcan como
  *Actualización disponible* y se actualizan con un clic; los que ya no forman parte de los Scientific
  colour maps se pueden quitar.
- QGIS 3.40 a 4.x; interfaz en español, inglés, árabe, chino, francés, griego, italiano, portugués y
  ruso.

## Citar los mapas de colores

Si usa los Scientific colour maps en una publicación, cítelos:

- Crameri, F. (2018). Scientific colour maps. Zenodo. <https://doi.org/10.5281/zenodo.1243862>
- Crameri, F. (2018), Geodynamic diagnostics, scientific visualisation and StagLab 3.0,
  *Geosci. Model Dev.*, 11, 2541-2562, <https://doi.org/10.5194/gmd-11-2541-2018>
- Crameri, F., G.E. Shephard, and P.J. Heron (2020), The misuse of colour in science communication,
  *Nature Communications*, 11, 5444, <https://doi.org/10.1038/s41467-020-19160-7>

## Licencia y créditos

- El complemento: licencia GNU GPL v2 – Sylvain Théry, CNRS, UMR 5281 ART-Dev.
- Los Scientific colour maps: licencia MIT – Copyright © 2026 Fabio Crameri.
- Código fuente: [GitLab Huma-Num](https://gitlab.huma-num.fr/sthery/scientific-colour-maps), con
  réplica en [GitHub](https://github.com/sylsta/scientific-colour-maps), donde se pueden
  [informar problemas](https://github.com/sylsta/scientific-colour-maps/issues).
