# La fenêtre de l'extension

Ouvrez-la par *Extensions → Scientific Color Maps V9 → Parcourir les palettes XML*, ou par le bouton
de la barre d'outils de l'extension.

## La liste des palettes

Les palettes sont rangées par catégories :

- **Général** : les palettes continues (batlow, vik, romaO…) ;
- **Palettes catégorielles** : les palettes de couleurs distinctes (batlowS, hawaiiS…) ;
- **Plus dans la version 9** : n'apparaît que si des palettes installées par une version précédente
  de l'extension ne font plus partie des Scientific colour maps.

| Colonne | Contenu |
|---|---|
| Rampe de couleurs | nom de la palette, avec sa case : cochée = installée |
| Aperçu | les couleurs de la palette |
| Palette | la famille à laquelle elle appartient (`batlow` pour batlowS, par exemple) |
| Taille | taille de son fichier |
| État | *Mise à jour disponible*, *Plus dans la version 9* ou *Nom déjà utilisé* (voir plus bas) |

Cliquez sur un en-tête de colonne pour trier la liste. La pastille en haut à droite donne le nombre de
palettes installées, et la ligne sous la liste le nombre de palettes disponibles.

## Installer et retirer des palettes

1. Cochez les palettes à installer, décochez celles à retirer. Cocher une catégorie coche toutes ses
   palettes.
2. Cliquez sur **Appliquer les modifications**, vérifiez la liste des changements et confirmez.

Les palettes installées sont ajoutées au gestionnaire de styles de QGIS, avec l'étiquette
`Sci.color.maps`, et réunies dans le groupe intelligent **Scientific Color Maps v9**. Elles ne sont pas
ajoutées à vos favoris.

Les boutons sous la liste aident à cocher :

- **Tout sélectionner** / **Tout désélectionner** : coche ou décoche toutes les palettes ;
- **Restaurer** : revient aux palettes réellement installées, sans rien appliquer ;
- **Gestionnaire de styles** : ouvre le gestionnaire de styles de QGIS ;
- **Aide** : ouvre le site des Scientific colour maps.

## Mise à jour disponible

Quand une palette installée par une version précédente de l'extension diffère de celle des Scientific
colour maps 9 (vik, cork, roma… ont été retouchées en version 9), son état est
**Mise à jour disponible**, l'aperçu montre les nouvelles couleurs et un bouton
**Mettre à jour N palette(s)** apparaît à côté d'*Appliquer les modifications*.

Cliquez dessus et confirmez : les palettes installées sont remplacées par les nouvelles. Leurs
étiquettes et leur état de favori sont conservés. Les couches déjà symbolisées avec ces palettes
gardent leurs couleurs : choisissez à nouveau la palette dans leur symbologie pour utiliser les
nouvelles.

Le bouton est grisé tant que des cases ont été modifiées : appliquez-les, ou cliquez sur *Restaurer*,
d'abord.

## Plus dans la version 9

Les palettes installées par une version précédente de l'extension qui ne font plus partie des
Scientific colour maps (naviaW et naviaWS, retirées en version 9) sont listées dans cette catégorie,
cochées, avec un aperçu tiré de la rampe de couleurs installée. Pour les retirer, décochez-les et
cliquez sur *Appliquer les modifications*. Elles ne peuvent pas être réinstallées.

## Nom déjà utilisé

Une palette grisée porte le nom d'une rampe de couleurs de votre gestionnaire de styles que
l'extension n'a pas installée (que vous avez importée ou créée). L'extension ne la remplace ni ne la
supprime jamais. Pour installer la Scientific colour map à la place, renommez ou supprimez votre rampe
de couleurs dans le gestionnaire de styles, puis rouvrez la fenêtre de l'extension.

## Utiliser les palettes dans QGIS

Une fois installées, les palettes figurent dans les listes de rampes de couleurs de QGIS, comme celles
fournies avec QGIS :

- **Raster** : *Propriétés de la couche → Symbologie*, type de rendu *Pseudo-couleur à bande unique*,
  puis la palette dans *Palette de couleurs* ;
- **Vecteur** : *Propriétés de la couche → Symbologie*, *Gradué* (palettes continues) ou *Catégorisé*
  (palettes catégorielles), puis *Palette de couleurs* ;
- **Gestionnaire de styles** : le groupe intelligent *Scientific Color Maps v9* les liste toutes.

*Inverser la palette de couleurs*, dans le menu de la palette, inverse une palette.

## Paramètres

*Extensions → Scientific Color Maps V9 → Paramètres* (ou *Préférences → Options… →
Scientific Color Maps V9*) ouvre la page de paramètres :

- **Mode débogage** : écrit plus de messages dans le panneau Journal de QGIS (onglet
  *Scientific Color Maps V9*) ;
- **Signaler un problème** : ouvre un nouveau ticket sur GitHub, avec votre système, votre version de
  QGIS et celle de l'extension déjà remplis ;
- **Rétablir les paramètres par défaut**.
