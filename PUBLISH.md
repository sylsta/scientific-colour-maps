# Publier une version de Scientific Color Maps

Procédure pour publier la version `X.Y.Z` (exemple : `3.0.0`). Toutes les commandes se lancent à la
racine du dépôt local.

Le dépôt de référence est **GitLab Huma-Num** (`origin`). GitHub n'est qu'un miroir mis à jour par la
CI : on ne pousse jamais dessus.

Qui fait quoi :

- **GitLab** teste (tests unitaires, et tests dans QGIS 3.40 / Qt5 et QGIS 4 / Qt6), fabrique le
  zip, le passe au même scan de sécurité que plugins.qgis.org (Bandit) et crée la release GitLab. Le
  job `sync_with_github` recopie les branches sur GitHub à chaque push sur `main` ; le job
  `sync_tag_with_github` y recopie le tag, seulement une fois les tests, le zip et le scan passés.
- **GitHub** reçoit le tag, ce qui lance le workflow `.github/workflows/release.yml` : il crée la
  release GitHub (notes du CHANGELOG et zip) et publie sur plugins.qgis.org, car les runners de
  Huma-Num n'ont pas accès à plugins.qgis.org.

Sans approbation demandée sur GitHub (étape 0), tout est automatique après `make release` : le zip
part sur plugins.qgis.org sans avoir été testé à la main. Avec approbation, la publication attend
qu'on ait testé le zip (étape 5).

## 0. Une seule fois : préparer GitLab et GitHub

Dans le projet GitLab Huma-Num :

1. *Settings → Repository → Protected tags* : protéger le motif `[0-9]*`. La variable
   `GITHUB_SSH_KEY` (miroir) est *Protected* : elle n'est transmise qu'aux branches et tags protégés,
   sans quoi `sync_tag_with_github` ne peut pas pousser le tag.
2. Rien à changer pour la clé `GITHUB_SSH_KEY` : celle qui pousse déjà les branches sur GitHub
   pousse aussi les tags.

Sur GitHub, dans `sylsta/scientific-colour-maps` :

1. *Settings → Actions → General* : Actions autorisées.
2. *Settings → Environments → New environment* : nom `plugins.qgis.org` (exactement), puis :
   - *Required reviewers* : soi-même, pour approuver chaque publication ; sans, la publication est
     automatique ;
   - *Deployment branches and tags* : *Selected branches and tags*, règle de **tag** `[0-9]*` ;
   - *Environment secrets* : `OSGEO_USER_NAME` et `OSGEO_USER_PASSWORD` (identifiants OSGeo, ceux
     de plugins.qgis.org).

## 1. Préparer la version

1. Se mettre à jour :

   ```
   git checkout main
   git pull
   ```

2. Dans `CHANGELOG.md`, juste après la ligne `<!-- --8<-- [start:changelog] -->`, ajouter la section
   de la version :

   ```
   ## X.Y.Z - AAAA-MM-JJ

   Added:

   - ...

   Fixed:

   - ...
   ```

   Des lignes `Added:`, `Changed:`, `Fixed:`, jamais de titres `###`. Ne pas toucher aux deux balises
   `<!-- --8<-- ... -->` : la documentation en a besoin.

3. Dans `scientific_color_maps/metadata.txt`, mettre `version=X.Y.Z` (trois nombres : le workflow
   GitHub ne part que pour un tag `X.Y.Z`).

4. Recopier le CHANGELOG dans `metadata.txt` (avec les dates) :

   ```
   make changelog
   ```

5. Si des textes de l'interface ont changé, mettre à jour les `.ts` et compiler les `.qm`
   (`scientific_color_maps/resources/i18n/`, scripts `1_generate_ts_files.sh` et
   `2_generate_qm_files.sh`) : les `.qm` livrés sont ceux du dépôt.

## 2. Vérifier en local

```
make test             # tests unitaires, dont la cohérence CHANGELOG.md / metadata.txt
make zip              # le zip, à installer dans QGIS 3 et QGIS 4
```

Dans QGIS : *Extensions → Installer/Gérer les extensions → Installer depuis un ZIP*, puis ouvrir la
fenêtre de l'extension.

## 3. Pousser et attendre la CI

```
git add -A
git commit -m "Version X.Y.Z"
git push origin main
```

Attendre que le pipeline de `main` soit **vert** : `test:unit`, `test:qgis3` (QGIS 3.40, Qt5) et
`test:qgis4` (QGIS 4, Qt6).

## 4. Poser le tag

```
make release
```

Vérifie que `CHANGELOG.md` et `metadata.txt` concordent, que l'on est sur `main` à jour et sans
modification en cours, et que le tag n'existe pas encore ; puis crée le tag `X.Y.Z` (annoté, **sans
`v`**) et le pousse sur GitLab. `make release-check` fait les mêmes vérifications sans rien créer.

## 5. Vérifier ce que produit la CI

Dans *Build → Pipelines*, le pipeline du tag lance les tests, puis :

- `package` : fabrique `scientific_color_maps.X.Y.Z.zip` (refuse si le tag n'est pas la `version=`
  de `metadata.txt`) ;
- `security` : le scan Bandit de plugins.qgis.org sur le contenu du zip, et sa taille (25 Mo au
  plus) ;
- `release:gitlab` : crée la release GitLab, avec les notes de la version et un lien direct vers le
  zip ;
- `sync_tag_with_github` : recopie le tag sur GitHub, si tout ce qui précède est passé ; sinon le tag
  reste sur GitLab et rien n'est publié.

Récupérer le zip **seul** (le bouton « Télécharger » d'un job donne un zip contenant le zip) :

- *Deploy → Releases → X.Y.Z*, lien `scientific_color_maps.X.Y.Z.zip` (pas les « Source code »,
  qui sont des archives du dépôt) ;
- ou l'URL directe
  `https://gitlab.huma-num.fr/sthery/scientific-colour-maps/-/jobs/artifacts/X.Y.Z/raw/scientific_color_maps.X.Y.Z.zip?job=package`.

Puis vérifier :

1. dans le zip, `scientific_color_maps/metadata.txt` : `version=X.Y.Z` et le `changelog` avec les
   dates ;
2. dans QGIS 3 et QGIS 4 : *Installer depuis un ZIP*, puis la fenêtre de l'extension.

## 6. Release GitHub et plugins.qgis.org

Sur GitHub, *Actions → Release on plugins.qgis.org*, ouvrir l'exécution du tag `X.Y.Z` (elle part
dès que le job `sync_tag_with_github` est passé) :

1. `package` refait le zip à partir du même tag, avec `make zip` : contenu identique à celui de
   GitLab ;
2. `github-release` crée la release GitHub `X.Y.Z` : notes de la section du `CHANGELOG.md`, zip
   joint. Relancé, il met à jour la release existante ;
3. `publish` envoie le zip sur plugins.qgis.org. Avec approbation : *Review deployments →
   plugins.qgis.org → Approve and deploy*, une fois le zip de GitLab testé (étape 5) ; *Reject*
   l'annule.

Pas d'exécution pour le tag ? GitHub n'en lance pas quand plus de trois tags arrivent d'un coup.
La lancer à la main : *Run workflow*, champ *Tag* = `X.Y.Z`. De même pour refaire seulement la
release GitHub d'une version déjà publiée : *Run workflow*, puis *Reject* sur `publish` (ou laisser
échouer : plugins.qgis.org refuse une version déjà publiée).

Le journal du job `publish` affiche les variables de proxy présentes et les adresses de
plugins.qgis.org, puis `Uploaded: plugin …, version …`. En cas d'échec :

- `OSGEO_USER_NAME and OSGEO_USER_PASSWORD are empty` : secrets absents de l'environnement
  `plugins.qgis.org` (étape 0) ;
- `HTTP error 401` ou `403` : identifiants OSGeo faux ;
- `Refused by the server: …` : le message de plugins.qgis.org (version déjà publiée,
  `metadata.txt` refusé…) ;
- `Connection failed: …` : plugins.qgis.org injoignable ; réessayer plus tard
  (*Re-run failed jobs*).

Selon le statut du compte sur plugins.qgis.org, la version est visible tout de suite ou après
validation par un modérateur. plugins.qgis.org passe aussi la version à son propre scan de
sécurité : un constat, même mineur, la **bloque** (c'est arrivé à la 2.0) ; le job `security` de
GitLab fait le même scan avant.

## Revenir en arrière

### Avant la publication sur plugins.qgis.org : refaire le tag

Le tag est faux, ou la version doit être corrigée :

0. Sur GitHub, si l'exécution du tag attend l'approbation : *Review deployments → Reject*.
1. Supprimer la release GitLab, si elle a été créée : *Deploy → Releases → X.Y.Z → Edit → Delete*
   (sinon GitLab refuse de recréer une release du même nom).
2. Supprimer le tag, en local et sur GitLab :

   ```
   git tag -d X.Y.Z
   git push origin :refs/tags/X.Y.Z
   ```

   Un tag protégé peut être refusé par `git push` : le supprimer alors dans *Code → Tags → X.Y.Z →
   Delete tag*.
3. Corriger, commiter, pousser, attendre un pipeline vert (étapes 1 à 3).
4. Reposer le tag sur le nouveau commit : `git pull`, puis `make release`.

Le pipeline du nouveau tag le recopie sur GitHub, à la place de l'ancien, quand les tests sont
passés ; le workflow met à jour la release GitHub et relance la publication.

Pour abandonner la version (pas de nouveau tag), supprimer aussi sur GitHub la release (*Releases →
X.Y.Z → Delete*) puis le tag (*Tags → X.Y.Z → Delete*) : le miroir ne recopie pas les suppressions
de tags.

### Après la publication sur plugins.qgis.org : nouvelle version

plugins.qgis.org refuse de republier un numéro de version : ne pas déplacer le tag. Publier une
version corrective `X.Y.(Z+1)` en reprenant la procédure depuis l'étape 1.

Pour retirer une version publiée défectueuse : sur plugins.qgis.org, page de l'extension, onglet des
versions, la supprimer (ou la marquer comme non approuvée) ; les utilisateurs se voient alors
proposer la version précédente.

### Annuler la version avant le tag

Rien n'est publié tant que le tag n'est pas poussé : annuler le commit de version avec

```
git revert <commit>
git push origin main
```

(`git revert` plutôt que `git reset` : `main` est déjà poussée et recopiée sur GitHub.)
