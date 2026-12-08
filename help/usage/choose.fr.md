# Choisir une palette

La classe de palette dépend de la nature des données. Toutes les Scientific colour maps sont
perceptuellement uniformes et lisibles par les personnes ayant un trouble de la vision des couleurs :
dans une classe, choisissez celle que vous préférez.

## Séquentielles : des valeurs basses aux valeurs hautes

![batlow](../assets/batlow.svg){ width=300 }

Pour des données qui vont des valeurs basses aux valeurs hautes, sans valeur particulière entre les
deux : altitude, densité, température, concentration… *batlow* est un bon choix par défaut.
*batlowW* et *batlowK* finissent en blanc et en noir ; *grayC* est une échelle de gris.

Séquentielles : batlow, batlowW, batlowK, glasgow, lipari, navia, hawaii, buda, imola, oslo, grayC,
nuuk, devon, lajolla, bamako, davos, bilbao, lapaz, acton, turku, tokyo.

## Divergentes : autour d'une valeur centrale

![vik](../assets/vik.svg){ width=300 }

Pour des données qui ont une valeur centrale significative – zéro, une moyenne, un seuil – et des
écarts de part et d'autre : anomalies, différences, gains et pertes. Placez le centre de la palette sur
cette valeur (par exemple avec un minimum et un maximum symétriques).

Divergentes : broc, cork, vik, lisbon, tofino, berlin, bam, roma, delphi, vanimo, managua, ston.

## Multi-séquentielles : deux domaines

![oleron](../assets/oleron.svg){ width=300 }

Deux palettes séquentielles côte à côte, avec un changement net entre elles : pour des données
partagées en deux domaines, comme la topographie et la bathymétrie autour du niveau de la mer. Placez
la rupture de la palette sur la valeur qui sépare les domaines.

Multi-séquentielles : oleron, bukavu, fes.

## Cycliques : données périodiques

![romaO](../assets/romaO.svg){ width=300 }

Les deux extrémités ont la même couleur : pour des données qui bouclent, comme des directions, des
angles, des phases, des heures de la journée ou des mois de l'année.

Cycliques : batlowO, romaO, bamO, brocO, corkO, vikO.

## Catégorielles : des classes

![batlowS](../assets/batlowS.svg){ width=300 }

Des palettes de couleurs distinctes pour des données en classes sans ordre : occupation du sol, unités
géologiques, catégories. Utilisez-les avec le rendu *Catégorisé* des couches vecteur, ou
*Valeurs uniques/palette* pour les rasters.

Le plugin les installe comme des dégradés discrets : chaque classe prend l'une des couleurs de la
palette, jamais un mélange de deux.

Catégorielles : les 21 palettes dont le nom finit par `S` (batlowS, hawaiiS, tokyoS…).

## Pour aller plus loin

Le [site des Scientific colour maps](https://www.fabiocrameri.ch/colourmaps/) donne d'autres conseils,
et Crameri, Shephard et Heron (2020),
[The misuse of colour in science communication](https://doi.org/10.1038/s41467-020-19160-7),
explique pourquoi certaines palettes courantes déforment les données.
