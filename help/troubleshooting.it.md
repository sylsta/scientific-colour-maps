# Risoluzione dei problemi

## Una mappa è in grigio: «Nome già usato»

Il tuo gestore degli stili contiene già una scala di colori con quel nome, che il plugin non ha
installato. Il plugin non la tocca. Vedi [Nome già usato](usage/window.md#nome-gia-usato).

## I miei layer non sono cambiati dopo «Aggiorna»

È normale: un layer conserva la propria copia della scala di colori con cui è stato simbolizzato.
Scegli di nuovo la mappa nella simbologia del layer per usare i colori della versione 9.

## Le mappe non compaiono in un altro profilo di QGIS

Le mappe sono installate nel gestore degli stili del profilo di QGIS corrente. Apri la finestra del
plugin nell'altro profilo e installale anche lì.

## Una mappa non compare nella finestra del plugin

La finestra elenca le mappe delle Scientific colour maps 9 fornite con il plugin. Le mappe installate
da una versione precedente e poi rimosse (naviaW, naviaWS) compaiono in *Non più nella versione 9*. Se
l'elenco è vuoto e la riga di stato indica *Directory non trovata*, l'installazione del plugin è
incompleta: reinstallalo.

## Messaggi ed errori

Quando una mappa non può essere installata, aggiornata o rimossa, un messaggio elenca gli errori. I
dettagli sono scritti anche nel pannello dei log di QGIS: *Visualizza → Pannelli → Messaggi di log*,
scheda *Scientific Color Maps V9*. La *modalità di debug* delle
[impostazioni](usage/window.md#impostazioni) aggiunge altri messaggi.

## Segnalare un problema

Usa il pulsante *Segnala un problema* della pagina delle impostazioni: apre una nuova segnalazione su
[GitHub](https://github.com/sylsta/scientific-colour-maps/issues) con il tuo sistema e le versioni di
QGIS e del plugin già compilati. Descrivi cosa hai fatto, cosa ti aspettavi e cosa è successo, e
incolla i messaggi del pannello dei log.

Le domande sulle mappe di colori stesse (i loro colori, una nuova mappa) vanno rivolte al loro autore:
<https://www.fabiocrameri.ch/colourmaps/>.
