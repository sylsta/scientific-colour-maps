# Installation

## Prérequis

QGIS **3.40** ou plus récent, y compris **QGIS 4**. L'extension n'a besoin de rien d'autre.

## Depuis le dépôt d'extensions QGIS (recommandé)

1. Dans QGIS, ouvrez *Extensions → Installer/Gérer les extensions…*
2. Dans *Toutes*, cherchez **Scientific Color Maps**.
3. Cliquez sur *Installer l'extension*.

L'extension ajoute :

- le menu *Extensions → Scientific Color Maps V9*, avec *Parcourir les palettes XML* (la fenêtre de
  l'extension), *Paramètres* et *Aide* ;
- une barre d'outils avec un bouton qui ouvre la fenêtre de l'extension ;
- une page *Scientific Color Maps V9* dans *Préférences → Options…*.

## Depuis un fichier zip

Un zip de chaque version est joint aux
[versions publiées sur GitHub](https://github.com/sylsta/scientific-colour-maps/releases). Dans QGIS,
ouvrez *Extensions → Installer/Gérer les extensions… → Installer depuis un ZIP*, choisissez le zip
et cliquez sur *Installer l'extension*.

## Mise à jour depuis la version 2 (Scientific colour maps 8)

Les palettes installées avec une version précédente restent dans votre gestionnaire de styles, et les
couches qui les utilisent ne changent pas. En ouvrant la fenêtre de l'extension après la mise à jour :

- les palettes dont les couleurs ont changé en version 9 sont signalées **Mise à jour disponible** :
  le bouton *Mettre à jour N palette(s)* les remplace par les nouvelles couleurs (voir
  [La fenêtre de l'extension](usage/window.md#mise-a-jour-disponible)) ;
- **naviaW** et **naviaWS**, retirées des Scientific colour maps, sont listées sous
  **Plus dans la version 9** : décochez-les et appliquez pour les retirer ;
- le groupe intelligent *Scientific Color Maps v8* du gestionnaire de styles est remplacé par
  *Scientific Color Maps v9*.

## Désinstallation

Avant de désinstaller, vous pouvez ouvrir la fenêtre de l'extension, cliquer sur
*Tout désélectionner* puis *Appliquer les modifications* pour retirer les palettes installées du
gestionnaire de styles. Désinstaller l'extension (*Extensions → Installer/Gérer les extensions… →
Installées → Désinstaller l'extension*) ne les retire pas : elles restent disponibles comme des
rampes de couleurs ordinaires.
