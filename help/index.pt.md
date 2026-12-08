---
hide:
  - navigation
---

# Scientific Color Maps

**Scientific Color Maps** é um plugin do QGIS que adiciona ao gestor de estilos do QGIS os
[Scientific colour maps](https://www.fabiocrameri.ch/colourmaps/) de Fabio Crameri, para os usar na
simbologia de qualquer camada raster ou vetorial.

Os Scientific colour maps são **percetualmente uniformes** (passos iguais nos dados são vistos como
passos iguais de cor), **percetualmente ordenados**, **legíveis por pessoas com deficiência na visão
das cores** e **legíveis a preto e branco**. Ao contrário dos mapas de cores arco-íris ou jet, não
criam padrões que não existem nos dados nem escondem os que existem.

[Instalar](install.md){ .md-button .md-button--primary }
[Usar o plugin](usage/window.md){ .md-button }

![Os Scientific colour maps, versão 9](assets/ScientificColourMaps9-FabioCrameri.png)

*Scientific colour maps 9 – Fabio Crameri, licença MIT.*

## O que traz ao QGIS

A versão 3 do plugin inclui os **Scientific colour maps 9** (novembro de 2026):

| Classe | Mapas de cores |
|---|---|
| Sequenciais | 21: batlow, batlowW, batlowK, glasgow, lipari, navia, hawaii, buda, imola, oslo, grayC, nuuk, devon, lajolla, bamako, davos, bilbao, lapaz, acton, turku, tokyo |
| Divergentes | 12: broc, cork, vik, lisbon, tofino, berlin, bam, roma, delphi, vanimo, managua, ston |
| Multissequenciais | 3: oleron, bukavu, fes |
| Cíclicos | 6: batlowO, romaO, bamO, brocO, corkO, vikO |
| Categóricos | 21 paletas de cores distintas, com o nome dos mapas sequenciais e um `S`: batlowS, hawaiiS… |

[Escolher um mapa de cores](usage/choose.md) explica que classe convém a que dados.

## Funções principais

- Uma janela lista os mapas de cores com uma pré-visualização: marque-os para os instalar no gestor de
  estilos, desmarque-os para os remover.
- Os mapas instalados têm a etiqueta `Sci.color.maps` e ficam reunidos no grupo inteligente
  *Scientific Color Maps v9* do gestor de estilos.
- O plugin só gere os mapas que instalou: uma rampa de cores com o mesmo nome vinda de outro lado nunca
  é substituída nem removida.
- Depois de uma atualização, os mapas cujas cores mudaram são assinalados como
  *Atualização disponível* e atualizam-se com um clique; os que já não fazem parte dos Scientific
  colour maps podem ser removidos.
- QGIS 3.40 a 4.x; interface em português, inglês, árabe, chinês, espanhol, francês, grego, italiano e
  russo.

## Citar os mapas de cores

Se usar os Scientific colour maps numa publicação, cite-os:

- Crameri, F. (2018). Scientific colour maps. Zenodo. <https://doi.org/10.5281/zenodo.1243862>
- Crameri, F. (2018), Geodynamic diagnostics, scientific visualisation and StagLab 3.0,
  *Geosci. Model Dev.*, 11, 2541-2562, <https://doi.org/10.5194/gmd-11-2541-2018>
- Crameri, F., G.E. Shephard, and P.J. Heron (2020), The misuse of colour in science communication,
  *Nature Communications*, 11, 5444, <https://doi.org/10.1038/s41467-020-19160-7>

## Licença e créditos

- O plugin: licença GNU GPL v2 – Sylvain Théry, CNRS, UMR 5281 ART-Dev.
- Os Scientific colour maps: licença MIT – Copyright © 2026 Fabio Crameri.
- Código-fonte: [GitLab Huma-Num](https://gitlab.huma-num.fr/sthery/scientific-colour-maps), com espelho
  no [GitHub](https://github.com/sylsta/scientific-colour-maps), onde se podem
  [reportar problemas](https://github.com/sylsta/scientific-colour-maps/issues).
