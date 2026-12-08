---
hide:
  - navigation
---

# Scientific Color Maps

**Scientific Color Maps** è un plugin di QGIS che aggiunge al gestore degli stili di QGIS le
[Scientific colour maps](https://www.fabiocrameri.ch/colourmaps/) di Fabio Crameri, per usarle nella
simbologia di qualsiasi layer raster o vettoriale.

Le Scientific colour maps sono **percettivamente uniformi** (passi uguali nei dati sono percepiti come
passi uguali di colore), **percettivamente ordinate**, **leggibili da persone con deficit della visione
dei colori** e **leggibili in bianco e nero**. A differenza delle mappe arcobaleno o jet, non creano
strutture assenti nei dati né nascondono quelle presenti.

[Installa](install.md){ .md-button .md-button--primary }
[Usa il plugin](usage/window.md){ .md-button }

![Le Scientific colour maps, versione 9](assets/ScientificColourMaps9-FabioCrameri.png)

*Scientific colour maps 9 – Fabio Crameri, licenza MIT.*

## Cosa porta in QGIS

La versione 3 del plugin contiene le **Scientific colour maps 9** (novembre 2026):

| Classe | Mappe di colori |
|---|---|
| Sequenziali | 21: batlow, batlowW, batlowK, glasgow, lipari, navia, hawaii, buda, imola, oslo, grayC, nuuk, devon, lajolla, bamako, davos, bilbao, lapaz, acton, turku, tokyo |
| Divergenti | 12: broc, cork, vik, lisbon, tofino, berlin, bam, roma, delphi, vanimo, managua, ston |
| Multisequenziali | 3: oleron, bukavu, fes |
| Cicliche | 6: batlowO, romaO, bamO, brocO, corkO, vikO |
| Categoriali | 21 tavolozze di colori distinti, con il nome delle mappe sequenziali e una `S`: batlowS, hawaiiS… |

[Scegliere una mappa di colori](usage/choose.md) spiega quale classe è adatta a quali dati.

## Funzioni principali

- Una finestra elenca le mappe di colori con un'anteprima: spuntale per installarle nel gestore degli
  stili, togli la spunta per rimuoverle.
- Le mappe installate hanno il tag `Sci.color.maps` e sono riunite nel gruppo intelligente
  *Scientific Color Maps v9* del gestore degli stili.
- Il plugin gestisce solo le mappe che ha installato: una scala di colori con lo stesso nome
  proveniente da altrove non viene mai sostituita né rimossa.
- Dopo un aggiornamento, le mappe i cui colori sono cambiati sono segnate *Aggiornamento disponibile*
  e si aggiornano con un clic; quelle che non fanno più parte delle Scientific colour maps possono
  essere rimosse.
- QGIS da 3.40 a 4.x; interfaccia in italiano, inglese, arabo, cinese, francese, greco, portoghese,
  russo e spagnolo.

## Citare le mappe di colori

Se usi le Scientific colour maps in una pubblicazione, citale:

- Crameri, F. (2018). Scientific colour maps. Zenodo. <https://doi.org/10.5281/zenodo.1243862>
- Crameri, F. (2018), Geodynamic diagnostics, scientific visualisation and StagLab 3.0,
  *Geosci. Model Dev.*, 11, 2541-2562, <https://doi.org/10.5194/gmd-11-2541-2018>
- Crameri, F., G.E. Shephard, and P.J. Heron (2020), The misuse of colour in science communication,
  *Nature Communications*, 11, 5444, <https://doi.org/10.1038/s41467-020-19160-7>

## Licenza e crediti

- Il plugin: licenza GNU GPL v2 – Sylvain Théry, CNRS, UMR 5281 ART-Dev.
- Le Scientific colour maps: licenza MIT – Copyright © 2026 Fabio Crameri.
- Codice sorgente: [GitLab Huma-Num](https://gitlab.huma-num.fr/sthery/scientific-colour-maps), con
  mirror su [GitHub](https://github.com/sylsta/scientific-colour-maps), dove si possono
  [segnalare problemi](https://github.com/sylsta/scientific-colour-maps/issues).
