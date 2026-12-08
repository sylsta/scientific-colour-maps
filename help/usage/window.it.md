# La finestra del plugin

Aprila con *Plugin → Scientific Color Maps V9 → Sfoglia le mappe di colori XML*, oppure con il
pulsante della barra degli strumenti del plugin.

## L'elenco delle mappe di colori

Le mappe sono ordinate per categorie:

- **Generale**: le mappe continue (batlow, vik, romaO…);
- **Tavolozze categoriali**: le tavolozze di colori distinti (batlowS, hawaiiS…);
- **Non più nella versione 9**: compare solo se mappe installate da una versione precedente del plugin
  non fanno più parte delle Scientific colour maps.

| Colonna | Contenuto |
|---|---|
| Scala di colori | nome della mappa, con la sua casella: spuntata = installata |
| Anteprima | i colori della mappa |
| Tavolozza | la famiglia a cui appartiene (`batlow` per batlowS, per esempio) |
| Dimensione | dimensione del suo file |
| Stato | *Aggiornamento disponibile*, *Non più nella versione 9* o *Nome già usato* (vedi sotto) |

Fai clic sull'intestazione di una colonna per ordinare l'elenco. Il badge in alto a destra indica il
numero di mappe installate, e la riga sotto l'elenco il numero di mappe disponibili.

## Installare e rimuovere mappe di colori

1. Spunta le mappe da installare, togli la spunta a quelle da rimuovere. Spuntare una categoria spunta
   tutte le sue mappe.
2. Fai clic su **Applica modifiche**, controlla l'elenco delle modifiche e conferma.

Le mappe installate sono aggiunte al gestore degli stili di QGIS, con il tag `Sci.color.maps`, e
riunite nel gruppo intelligente **Scientific Color Maps v9**. Non sono aggiunte ai preferiti.

I pulsanti sotto l'elenco aiutano con le spunte:

- **Seleziona tutto** / **Deseleziona tutto**: spunta o toglie la spunta a tutte le mappe;
- **Ripristina**: torna alle mappe effettivamente installate, senza applicare nulla;
- **Gestore degli stili**: apre il gestore degli stili di QGIS;
- **Aiuto**: apre il sito delle Scientific colour maps.

## Aggiornamento disponibile

Quando una mappa installata da una versione precedente del plugin è diversa da quella delle Scientific
colour maps 9 (vik, cork, roma… sono state ritoccate nella versione 9), il suo stato è
**Aggiornamento disponibile**, l'anteprima mostra i nuovi colori e accanto ad *Applica modifiche*
compare un pulsante **Aggiorna N tavolozza/e**.

Fai clic e conferma: le mappe installate sono sostituite dalle nuove. I loro tag e lo stato di
preferito sono mantenuti. I layer già simbolizzati con queste mappe mantengono i loro colori: scegli di
nuovo la mappa nella loro simbologia per usare quelli nuovi.

Il pulsante è disattivato finché ci sono spunte modificate: applicale, o fai clic su *Ripristina*,
prima.

## Non più nella versione 9

Le mappe installate da una versione precedente del plugin che non fanno più parte delle Scientific
colour maps (naviaW e naviaWS, rimosse nella versione 9) sono elencate in questa categoria, spuntate,
con un'anteprima ricavata dalla scala di colori installata. Per rimuoverle, togli la spunta e fai clic
su *Applica modifiche*. Non possono essere reinstallate.

## Nome già usato

Una mappa in grigio ha il nome di una scala di colori del tuo gestore degli stili che il plugin non ha
installato (una che hai importato o creato). Il plugin non la sostituisce né la rimuove mai. Per
installare al suo posto la Scientific colour map, rinomina o elimina la tua scala di colori nel gestore
degli stili, poi riapri la finestra del plugin.

## Usare le mappe di colori in QGIS

Una volta installate, le mappe compaiono negli elenchi delle scale di colori di QGIS, come quelle
fornite con QGIS:

- **Raster**: *Proprietà layer → Simbologia*, tipo di visualizzazione *Banda singola falsi colori*, poi
  la mappa in *Scala di colori*;
- **Vettoriale**: *Proprietà layer → Simbologia*, *Graduato* (mappe continue) o *Categorizzato*
  (tavolozze categoriali), poi *Scala di colori*;
- **Gestore degli stili**: il gruppo intelligente *Scientific Color Maps v9* le elenca tutte.

*Inverti scala colori*, nel menu della scala, inverte una mappa.

## Impostazioni

*Plugin → Scientific Color Maps V9 → Impostazioni* (oppure *Impostazioni → Opzioni… →
Scientific Color Maps V9*) apre la pagina delle impostazioni:

- **Modalità di debug**: scrive più messaggi nel pannello dei log di QGIS (scheda
  *Scientific Color Maps V9*);
- **Segnala un problema**: apre una nuova segnalazione su GitHub, con il tuo sistema e le versioni di
  QGIS e del plugin già compilati;
- **Ripristina le impostazioni predefinite**.
