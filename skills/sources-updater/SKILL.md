# Skill : Mise à jour des sources externes

## Objectif
Maintenir les fichiers sources et leurs fiches `docs/sources/` à jour.
Entièrement automatique ; demander à l'opérateur uniquement en cas de doute réel.

## Structure des sources

Chaque source a son propre dossier dans `sources/<id>/` :
- `README.md` — description de la source et instructions de mise à jour
- `md/` — contenu scrappé ou converti depuis PDF (commité, versionné)
- `pdf/` — PDFs originaux (Git LFS, si applicable)

## Workflow

### 1. Sélection des sources

Lister les sources disponibles :
```bash
ls sources/*/README.md
```

Filtrer sur le topic demandé (lire les tableaux de métadonnées dans chaque `README.md`),
ou traiter toutes les sources si non spécifié.

### 2. Pour chaque source : lire et suivre les instructions

Lire `sources/<id>/README.md` et exécuter les instructions de mise à jour qui s'y
trouvent. Chaque `README.md` est la référence pour :
- La commande de scraping ou de téléchargement
- La fréquence et les conditions de mise à jour
- Les chemins des fichiers concernés
- Les points de vigilance spécifiques à la source

### 3. Vérifier et mettre à jour les fiches `docs/sources/`

Pour chaque source modifiée, vérifier que la fiche `docs/sources/<id>.md` (ou
`docs/sources/<id>/index.md` pour les sources à sous-pages) reflète le contenu mis à
jour.

**Si une fiche est absente ou un stub** : la créer selon le **layout P1/P2/P3** (voir
CLAUDE.md « Organisation des fiches sources » ; modèle `docs/sources/_template.md`).
Contenu obligatoire :
- **Front-matter de validité** : `source_id`, `statut`, `date_publication`,
  `remplace`/`remplace_par`, `validite`.
- Tableau de métadonnées (type, émetteur, URL, version/date, cadence, ID)
- **Périmètre** : 3-5 phrases sur ce que couvre la source
- **Points clés / Sections clés** : pour chaque partie importante, ce qu'on y trouve
  (pas juste le titre — décrire le contenu avec les chiffres et références utiles)
- **Articles KB associés** : liens vers les pages `docs/` qui s'appuient sur cette source
- **Notes de mise à jour** : tableau avec la date d'ajout

Mettre à jour `docs/sources/index.md`, le `.pages` du répertoire, et — pour une source
multi-documents — la section **« Cartographie des fiches »** du `README.md`.

**Changement de fond** (nouveau contenu, chiffres modifiés, sections supprimées) :
mettre à jour les Points clés, le tableau « Notes de mise à jour », **et le front-matter de
validité** (`date_publication`, et `validite` au niveau section si une partie devient obsolète).

**Changement majeur / supersession** : si la nouvelle source (ou version) **remplace** un
dispositif décrit par une autre source, l'enregistrer **au moment d'ingérer la plus récente** :
`remplace: [ancien_id]` sur la nouvelle fiche **et** `remplace_par: [nouvel_id]` + `statut:
obsolete`/`partiellement-obsolete` sur l'ancienne (seul mécanisme qui capte la
*suppression-par-silence*). Pour une refonte du `md/`, sauvegarder l'ancienne version sous
`sources/<id>/md/<sujet>-YYYY-MM-DD.md` avant d'écraser ; ne jamais éditer `md/` pour
« corriger » un contenu devenu faux (il reste la preuve datée).

### 4. Finalisation

```bash
qmd update -c sources  # réindexer la collection sources
uv run mkdocs build 2>&1 | grep -E "^(ERROR|WARNING)" | grep -v git-revision
```

Logger dans `log.md` pour chaque source modifiée :
```
## [YYYY-MM-DD] ingest | <id> — <description du changement>
```
