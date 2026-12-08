# Elegir un mapa de colores

La clase de mapa depende de la naturaleza de los datos. Todos los Scientific colour maps son
perceptualmente uniformes y legibles por personas con deficiencias en la visión del color: dentro de
una clase, elija el que prefiera.

## Secuenciales: de valores bajos a altos

![batlow](../assets/batlow.svg){ width=300 }

Para datos que van de valores bajos a altos sin ningún valor especial entre ellos: altitud, densidad,
temperatura, concentración… *batlow* es una buena opción por defecto. *batlowW* y *batlowK* terminan
en blanco y en negro; *grayC* es una escala de grises.

Secuenciales: batlow, batlowW, batlowK, glasgow, lipari, navia, hawaii, buda, imola, oslo, grayC,
nuuk, devon, lajolla, bamako, davos, bilbao, lapaz, acton, turku, tokyo.

## Divergentes: alrededor de un valor central

![vik](../assets/vik.svg){ width=300 }

Para datos con un valor central significativo – cero, una media, un umbral – y desviaciones a ambos
lados: anomalías, diferencias, ganancias y pérdidas. Sitúe el centro del mapa en ese valor (por
ejemplo con un mínimo y un máximo simétricos).

Divergentes: broc, cork, vik, lisbon, tofino, berlin, bam, roma, delphi, vanimo, managua, ston.

## Multisecuenciales: dos dominios

![oleron](../assets/oleron.svg){ width=300 }

Dos mapas secuenciales uno junto al otro, con un cambio brusco entre ellos: para datos divididos en dos
dominios, como la topografía y la batimetría alrededor del nivel del mar. Sitúe la ruptura del mapa en
el valor que separa los dominios.

Multisecuenciales: oleron, bukavu, fes.

## Cíclicos: datos periódicos

![romaO](../assets/romaO.svg){ width=300 }

Los dos extremos tienen el mismo color: para datos que vuelven al inicio, como direcciones, ángulos,
fases, horas del día o meses del año.

Cíclicos: batlowO, romaO, bamO, brocO, corkO, vikO.

## Categóricos: clases

![batlowS](../assets/batlowS.svg){ width=300 }

Paletas de colores distintos para datos en clases sin orden: usos del suelo, unidades geológicas,
categorías. Úselas con el renderizador *Categorizado* de las capas vectoriales, o *Valores
únicos/paletizado* para los rásteres.

El complemento las instala como rampas de color discretas: cada clase toma uno de los colores de
la paleta, nunca una mezcla de dos.

Categóricos: las 21 paletas cuyo nombre termina en `S` (batlowS, hawaiiS, tokyoS…).

## Más información

El [sitio de los Scientific colour maps](https://www.fabiocrameri.ch/colourmaps/) ofrece más
consejos, y Crameri, Shephard y Heron (2020),
[The misuse of colour in science communication](https://doi.org/10.1038/s41467-020-19160-7),
explica por qué algunos mapas de colores habituales distorsionan los datos.
