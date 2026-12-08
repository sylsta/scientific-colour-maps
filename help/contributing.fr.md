# Contribuer

Le code source est sur [GitLab Huma-Num](https://gitlab.huma-num.fr/sthery/scientific-colour-maps), en
miroir sur [GitHub](https://github.com/sylsta/scientific-colour-maps), où l'on
[signale les problèmes](https://github.com/sylsta/scientific-colour-maps/issues). Merci de respecter le
[code de conduite](https://github.com/sylsta/scientific-colour-maps/blob/main/CODE_OF_CONDUCT.md).

## Organisation du dépôt

| Chemin | Contenu |
|---|---|
| `scientific_color_maps/` | l'extension : `plugin_main.py`, `gui/` (fenêtre de l'extension, page de paramètres), `toolbelt/` (synchronisation du style, comparaison des rampes, paramètres, journal) |
| `scientific_color_maps/resources/ScientificColourMaps9/` | la version complète des Scientific colour maps, telle que publiée par Fabio Crameri ; le zip de l'extension n'en prend que les fichiers QGIS, SVG, TXT et PDF |
| `scientific_color_maps/resources/i18n/` | traductions (sources `.ts`, fichiers compilés `.qm`) |
| `tests/unit/` | tests sans QGIS |
| `tests/qgis/` | tests qui ont besoin de QGIS |
| `help/` | cette documentation (MkDocs) |
| `scripts/` | changelog, profil de traduction et envoi sur plugins.qgis.org |

## Compatibilité

L'extension fonctionne sous QGIS 3 (Qt5) et QGIS 4 (Qt6) : écrivez les énumérations Qt en entier
(`Qt.ItemDataRole.UserRole`, `QMessageBox.StandardButton.Ok`), utilisez `exec()` plutôt que `exec_()`,
et n'utilisez que des fonctions de QGIS présentes depuis QGIS 3.40.

## Tests

```bash
python3 -m pip install -U -r requirements/testing.txt
make test         # tests unitaires, sans QGIS
make test-qgis    # depuis un environnement Python avec QGIS
```

La CI GitLab lance les tests unitaires, et les tests QGIS sous QGIS 3.40 (Qt5) et QGIS 4 (Qt6), à
chaque push et merge request.

## Traductions

L'interface est traduite dans `scientific_color_maps/resources/i18n/` (outils Qt Linguist
nécessaires, par exemple `sudo apt install qttools5-dev-tools`) :

```bash
python3 scripts/generate_translation_profile.py
cd scientific_color_maps/resources/i18n
pylupdate5 -noobsolete plugin_translation.pro   # met à jour les .ts depuis le code
linguist plugin_translation_fr.ts               # traduire
lrelease plugin_translation_*.ts                # compile les .qm, livrés avec l'extension
```

## Documentation

La documentation est écrite en Markdown dans `help/`, un fichier par page et par langue
(`install.en.md`, `install.fr.md`… ; l'anglais est utilisé quand une traduction manque), et construite
avec MkDocs :

```bash
python3 -m pip install -U -r requirements/documentation.txt
make docs         # construit dans site/, s'arrête au moindre avertissement
make docs-serve   # aperçu sur http://127.0.0.1:8000
```

Read the Docs la publie depuis le miroir GitHub à chaque push sur `main`.

## Changelog et versions

Les changements s'écrivent dans `CHANGELOG.md` (lignes `Added:`, `Changed:`, `Fixed:` dans une section
`## X.Y.Z - date`), puis sont recopiés dans `metadata.txt` par `make changelog`. La procédure de
publication est dans
[PUBLISH.md](https://github.com/sylsta/scientific-colour-maps/blob/main/PUBLISH.md).
