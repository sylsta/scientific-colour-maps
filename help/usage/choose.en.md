# Choosing a colour map

The class of colour map follows the nature of the data. All the Scientific colour maps are
perceptually uniform and readable by people with colour-vision deficiency: within a class, choose
the one you prefer.

## Sequential: values from low to high

![batlow](../assets/batlow.svg){ width=300 }

For data that go from low to high values with no particular value in between: elevation, density,
temperature, concentration… *batlow* is a good default. *batlowW* and *batlowK* end in white and
black; *grayC* is a grey scale.

Sequential: batlow, batlowW, batlowK, glasgow, lipari, navia, hawaii, buda, imola, oslo, grayC, nuuk,
devon, lajolla, bamako, davos, bilbao, lapaz, acton, turku, tokyo.

## Diverging: around a central value

![vik](../assets/vik.svg){ width=300 }

For data with a meaningful central value – zero, a mean, a threshold – and departures on both sides:
anomalies, differences, gains and losses. Set the centre of the colour map on that value (for
example with a symmetric minimum and maximum).

Diverging: broc, cork, vik, lisbon, tofino, berlin, bam, roma, delphi, vanimo, managua, ston.

## Multi-sequential: two domains

![oleron](../assets/oleron.svg){ width=300 }

Two sequential colour maps side by side, with a sharp change between them: for data split into two
domains, such as topography and bathymetry around sea level. Set the break of the colour map on the
value that separates the domains.

Multi-sequential: oleron, bukavu, fes.

## Cyclic: periodic data

![romaO](../assets/romaO.svg){ width=300 }

The two ends have the same colour: for data that wrap around, such as directions, angles, phases,
times of day or months of the year.

Cyclic: batlowO, romaO, bamO, brocO, corkO, vikO.

## Categorical: classes

![batlowS](../assets/batlowS.svg){ width=300 }

Palettes of distinct colours for data in classes with no order: land use, geological units,
categories. Use them with the *Categorized* renderer of vector layers or with *Paletted/Unique
values* for rasters.

The plugin installs them as discrete colour ramps: each class takes one of the colours of the
palette, never a blend of two.

Categorical: the 21 palettes whose name ends with `S` (batlowS, hawaiiS, tokyoS…).

## More

The [website of the Scientific colour maps](https://www.fabiocrameri.ch/colourmaps/) gives more
advice, and Crameri, Shephard and Heron (2020),
[The misuse of colour in science communication](https://doi.org/10.1038/s41467-020-19160-7),
explains why some common colour maps distort the data.
