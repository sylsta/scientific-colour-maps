# Escolher um mapa de cores

A classe de mapa depende da natureza dos dados. Todos os Scientific colour maps são percetualmente
uniformes e legíveis por pessoas com deficiência na visão das cores: dentro de uma classe, escolha o
que preferir.

## Sequenciais: de valores baixos a altos

![batlow](../assets/batlow.svg){ width=300 }

Para dados que vão de valores baixos a altos sem nenhum valor especial entre eles: altitude,
densidade, temperatura, concentração… *batlow* é uma boa escolha por defeito. *batlowW* e *batlowK*
terminam em branco e em preto; *grayC* é uma escala de cinzentos.

Sequenciais: batlow, batlowW, batlowK, glasgow, lipari, navia, hawaii, buda, imola, oslo, grayC, nuuk,
devon, lajolla, bamako, davos, bilbao, lapaz, acton, turku, tokyo.

## Divergentes: em torno de um valor central

![vik](../assets/vik.svg){ width=300 }

Para dados com um valor central significativo – zero, uma média, um limiar – e desvios para os dois
lados: anomalias, diferenças, ganhos e perdas. Coloque o centro do mapa nesse valor (por exemplo com um
mínimo e um máximo simétricos).

Divergentes: broc, cork, vik, lisbon, tofino, berlin, bam, roma, delphi, vanimo, managua, ston.

## Multissequenciais: dois domínios

![oleron](../assets/oleron.svg){ width=300 }

Dois mapas sequenciais lado a lado, com uma mudança brusca entre eles: para dados divididos em dois
domínios, como a topografia e a batimetria em torno do nível do mar. Coloque a quebra do mapa no valor
que separa os domínios.

Multissequenciais: oleron, bukavu, fes.

## Cíclicos: dados periódicos

![romaO](../assets/romaO.svg){ width=300 }

As duas extremidades têm a mesma cor: para dados que voltam ao início, como direções, ângulos, fases,
horas do dia ou meses do ano.

Cíclicos: batlowO, romaO, bamO, brocO, corkO, vikO.

## Categóricos: classes

![batlowS](../assets/batlowS.svg){ width=300 }

Paletas de cores distintas para dados em classes sem ordem: uso do solo, unidades geológicas,
categorias. Use-as com a visualização *Categorizado* das camadas vetoriais, ou *Valores
únicos/paleta* para os rasters.

O complemento instala-as como rampas de cores discretas: cada classe recebe uma das cores da
paleta, nunca uma mistura de duas.

Categóricos: as 21 paletas cujo nome termina em `S` (batlowS, hawaiiS, tokyoS…).

## Saber mais

O [sítio dos Scientific colour maps](https://www.fabiocrameri.ch/colourmaps/) dá mais conselhos, e
Crameri, Shephard e Heron (2020),
[The misuse of colour in science communication](https://doi.org/10.1038/s41467-020-19160-7),
explica porque é que alguns mapas de cores comuns distorcem os dados.
