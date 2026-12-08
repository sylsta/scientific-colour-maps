---
hide:
  - navigation
---

# Scientific Color Maps

Το **Scientific Color Maps** είναι ένα πρόσθετο του QGIS που προσθέτει στον διαχειριστή στυλ του QGIS
τις [Scientific colour maps](https://www.fabiocrameri.ch/colourmaps/) του Fabio Crameri, ώστε να
χρησιμοποιούνται στον συμβολισμό οποιουδήποτε ψηφιδωτού ή διανυσματικού επιπέδου.

Οι Scientific colour maps είναι **αντιληπτικά ομοιόμορφες** (ίσα βήματα στα δεδομένα φαίνονται ως ίσα
βήματα χρώματος), **αντιληπτικά διατεταγμένες**, **αναγνώσιμες από άτομα με διαταραχές της
χρωματικής όρασης** και **αναγνώσιμες σε ασπρόμαυρο**. Σε αντίθεση με τους χάρτες ουράνιου τόξου ή
jet, δεν δημιουργούν μοτίβα που δεν υπάρχουν στα δεδομένα ούτε κρύβουν όσα υπάρχουν.

[Εγκατάσταση](install.md){ .md-button .md-button--primary }
[Χρήση του πρόσθετου](usage/window.md){ .md-button }

![Οι Scientific colour maps, έκδοση 9](assets/ScientificColourMaps9-FabioCrameri.png)

*Scientific colour maps 9 – Fabio Crameri, άδεια MIT.*

## Τι προσφέρει στο QGIS

Η έκδοση 3 του πρόσθετου περιέχει τις **Scientific colour maps 9** (Νοέμβριος 2026):

| Κατηγορία | Χρωματικοί χάρτες |
|---|---|
| Διαδοχικοί | 21: batlow, batlowW, batlowK, glasgow, lipari, navia, hawaii, buda, imola, oslo, grayC, nuuk, devon, lajolla, bamako, davos, bilbao, lapaz, acton, turku, tokyo |
| Αποκλίνοντες | 12: broc, cork, vik, lisbon, tofino, berlin, bam, roma, delphi, vanimo, managua, ston |
| Πολλαπλά διαδοχικοί | 3: oleron, bukavu, fes |
| Κυκλικοί | 6: batlowO, romaO, bamO, brocO, corkO, vikO |
| Κατηγορικοί | 21 παλέτες διακριτών χρωμάτων, με το όνομα των διαδοχικών χαρτών και ένα `S`: batlowS, hawaiiS… |

Η σελίδα [Επιλογή χρωματικού χάρτη](usage/choose.md) εξηγεί ποια κατηγορία ταιριάζει σε ποια δεδομένα.

## Κύριες λειτουργίες

- Ένα παράθυρο εμφανίζει τους χρωματικούς χάρτες με προεπισκόπηση: επιλέξτε τους για να τους
  εγκαταστήσετε στον διαχειριστή στυλ, αποεπιλέξτε τους για να τους αφαιρέσετε.
- Οι εγκατεστημένοι χάρτες έχουν την ετικέτα `Sci.color.maps` και συγκεντρώνονται στην έξυπνη ομάδα
  *Scientific Color Maps v9* του διαχειριστή στυλ.
- Το πρόσθετο διαχειρίζεται μόνο τους χάρτες που εγκατέστησε: μια χρωματική κλίμακα με το ίδιο όνομα
  από άλλη πηγή δεν αντικαθίσταται ούτε αφαιρείται ποτέ.
- Μετά από μια αναβάθμιση, οι χάρτες των οποίων τα χρώματα άλλαξαν σημειώνονται
  *Διαθέσιμη ενημέρωση* και ενημερώνονται με ένα κλικ· όσοι δεν ανήκουν πλέον στις Scientific colour
  maps μπορούν να αφαιρεθούν.
- QGIS 3.40 έως 4.x· διεπαφή στα ελληνικά, αγγλικά, αραβικά, γαλλικά, ισπανικά, ιταλικά, κινεζικά,
  πορτογαλικά και ρωσικά.

## Αναφορά στους χρωματικούς χάρτες

Αν χρησιμοποιείτε τις Scientific colour maps σε μια δημοσίευση, παρακαλούμε να τις αναφέρετε:

- Crameri, F. (2018). Scientific colour maps. Zenodo. <https://doi.org/10.5281/zenodo.1243862>
- Crameri, F. (2018), Geodynamic diagnostics, scientific visualisation and StagLab 3.0,
  *Geosci. Model Dev.*, 11, 2541-2562, <https://doi.org/10.5194/gmd-11-2541-2018>
- Crameri, F., G.E. Shephard, and P.J. Heron (2020), The misuse of colour in science communication,
  *Nature Communications*, 11, 5444, <https://doi.org/10.1038/s41467-020-19160-7>

## Άδεια και συντελεστές

- Το πρόσθετο: άδεια GNU GPL v2 – Sylvain Théry, CNRS, UMR 5281 ART-Dev.
- Οι Scientific colour maps: άδεια MIT – Copyright © 2026 Fabio Crameri.
- Πηγαίος κώδικας: [GitLab Huma-Num](https://gitlab.huma-num.fr/sthery/scientific-colour-maps), με
  αντίγραφο στο [GitHub](https://github.com/sylsta/scientific-colour-maps), όπου μπορείτε να
  [αναφέρετε προβλήματα](https://github.com/sylsta/scientific-colour-maps/issues).
