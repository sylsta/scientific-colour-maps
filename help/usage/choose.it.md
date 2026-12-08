# Scegliere una mappa di colori

La classe di mappa dipende dalla natura dei dati. Tutte le Scientific colour maps sono percettivamente
uniformi e leggibili da persone con deficit della visione dei colori: all'interno di una classe, scegli
quella che preferisci.

## Sequenziali: da valori bassi a valori alti

![batlow](../assets/batlow.svg){ width=300 }

Per dati che vanno da valori bassi a valori alti senza un valore particolare nel mezzo: quota,
densità, temperatura, concentrazione… *batlow* è una buona scelta predefinita. *batlowW* e *batlowK*
terminano in bianco e in nero; *grayC* è una scala di grigi.

Sequenziali: batlow, batlowW, batlowK, glasgow, lipari, navia, hawaii, buda, imola, oslo, grayC, nuuk,
devon, lajolla, bamako, davos, bilbao, lapaz, acton, turku, tokyo.

## Divergenti: attorno a un valore centrale

![vik](../assets/vik.svg){ width=300 }

Per dati con un valore centrale significativo – zero, una media, una soglia – e scostamenti da
entrambe le parti: anomalie, differenze, guadagni e perdite. Posiziona il centro della mappa su quel
valore (per esempio con un minimo e un massimo simmetrici).

Divergenti: broc, cork, vik, lisbon, tofino, berlin, bam, roma, delphi, vanimo, managua, ston.

## Multisequenziali: due domini

![oleron](../assets/oleron.svg){ width=300 }

Due mappe sequenziali affiancate, con un cambio netto tra loro: per dati divisi in due domini, come la
topografia e la batimetria attorno al livello del mare. Posiziona la rottura della mappa sul valore che
separa i domini.

Multisequenziali: oleron, bukavu, fes.

## Cicliche: dati periodici

![romaO](../assets/romaO.svg){ width=300 }

Le due estremità hanno lo stesso colore: per dati che ricominciano dall'inizio, come direzioni, angoli,
fasi, ore del giorno o mesi dell'anno.

Cicliche: batlowO, romaO, bamO, brocO, corkO, vikO.

## Categoriali: classi

![batlowS](../assets/batlowS.svg){ width=300 }

Tavolozze di colori distinti per dati in classi senza ordine: uso del suolo, unità geologiche,
categorie. Usale con la visualizzazione *Categorizzato* dei layer vettoriali, o *Valori
univoci/paletta* per i raster.

Il plugin le installa come scale di colori discrete: ogni classe prende uno dei colori della
tavolozza, mai una miscela di due.

Categoriali: le 21 tavolozze il cui nome termina con `S` (batlowS, hawaiiS, tokyoS…).

## Per saperne di più

Il [sito delle Scientific colour maps](https://www.fabiocrameri.ch/colourmaps/) offre altri consigli,
e Crameri, Shephard e Heron (2020),
[The misuse of colour in science communication](https://doi.org/10.1038/s41467-020-19160-7),
spiega perché alcune mappe di colori comuni distorcono i dati.
