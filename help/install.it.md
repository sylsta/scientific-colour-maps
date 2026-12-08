# Installazione

## Requisiti

QGIS **3.40** o successivo, compreso **QGIS 4**. Il plugin non richiede altro.

## Dal repository dei plugin di QGIS (consigliato)

1. In QGIS, apri *Plugin → Gestisci e installa plugin…*
2. In *Tutti*, cerca **Scientific Color Maps**.
3. Fai clic su *Installa plugin*.

Il plugin aggiunge:

- il menu *Plugin → Scientific Color Maps V9*, con *Sfoglia le mappe di colori XML* (la finestra del
  plugin), *Impostazioni* e *Aiuto*;
- una barra degli strumenti con un pulsante che apre la finestra del plugin;
- una pagina *Scientific Color Maps V9* in *Impostazioni → Opzioni…*.

## Da un file zip

A ogni versione è allegato uno zip nelle
[release su GitHub](https://github.com/sylsta/scientific-colour-maps/releases). In QGIS, apri
*Plugin → Gestisci e installa plugin… → Installa da ZIP*, scegli lo zip e fai clic su
*Installa plugin*.

## Aggiornare dalla versione 2 (Scientific colour maps 8)

Le mappe di colori installate con una versione precedente restano nel gestore degli stili, e i layer
che le usano non cambiano. Aprendo la finestra del plugin dopo l'aggiornamento:

- le mappe i cui colori sono cambiati nella versione 9 sono segnate **Aggiornamento disponibile**: il
  pulsante *Aggiorna N tavolozza/e* le sostituisce con i nuovi colori (vedi
  [La finestra del plugin](usage/window.md#aggiornamento-disponibile));
- **naviaW** e **naviaWS**, rimosse dalle Scientific colour maps, sono elencate in
  **Non più nella versione 9**: togli la spunta e applica per rimuoverle;
- il gruppo intelligente *Scientific Color Maps v8* del gestore degli stili è sostituito da
  *Scientific Color Maps v9*.

## Disinstallazione

Prima di disinstallare, puoi aprire la finestra del plugin, fare clic su *Deseleziona tutto* e poi su
*Applica modifiche* per rimuovere le mappe installate dal gestore degli stili. Disinstallare il plugin
(*Plugin → Gestisci e installa plugin… → Installati → Disinstalla plugin*) non le rimuove: restano
disponibili come normali scale di colori.
