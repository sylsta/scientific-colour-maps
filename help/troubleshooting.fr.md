# Dépannage

## Une palette est grisée : « Nom déjà utilisé »

Votre gestionnaire de styles contient déjà une rampe de couleurs de ce nom, que l'extension n'a pas
installée. L'extension n'y touche pas. Voir [Nom déjà utilisé](usage/window.md#nom-deja-utilise).

## Mes couches n'ont pas changé après « Mettre à jour »

C'est normal : une couche garde sa propre copie de la rampe de couleurs avec laquelle elle a été
symbolisée. Choisissez à nouveau la palette dans la symbologie de la couche pour utiliser les couleurs
de la version 9.

## Les palettes n'apparaissent pas dans un autre profil QGIS

Les palettes sont installées dans le gestionnaire de styles du profil QGIS courant. Ouvrez la fenêtre
de l'extension dans l'autre profil et installez-les là aussi.

## Une palette n'apparaît pas dans la fenêtre de l'extension

La fenêtre liste les palettes des Scientific colour maps 9 livrées avec l'extension. Les palettes
installées par une version précédente et retirées depuis (naviaW, naviaWS) apparaissent sous
*Plus dans la version 9*. Si la liste est vide et que la ligne d'état indique
*Répertoire introuvable*, l'installation de l'extension est incomplète : réinstallez-la.

## Messages et erreurs

Quand une palette ne peut pas être installée, mise à jour ou retirée, un message liste les échecs. Le
détail est aussi écrit dans le panneau Journal de QGIS : *Vue → Panneaux → Journal des messages*,
onglet *Scientific Color Maps V9*. Le *mode débogage* des [paramètres](usage/window.md#parametres)
y ajoute d'autres messages.

## Signaler un problème

Utilisez le bouton *Signaler un problème* de la page de paramètres : il ouvre un nouveau ticket sur
[GitHub](https://github.com/sylsta/scientific-colour-maps/issues) avec votre système, votre version de
QGIS et celle de l'extension déjà remplis. Décrivez ce que vous avez fait, ce que vous attendiez et ce
qui s'est passé, et collez les messages du panneau Journal.

Les questions sur les palettes elles-mêmes (leurs couleurs, une nouvelle palette) s'adressent à leur
auteur : <https://www.fabiocrameri.ch/colourmaps/>.
