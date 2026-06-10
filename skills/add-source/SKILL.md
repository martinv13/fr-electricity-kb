# Skill : Ajout d'une source

## Objectif
Intégrer une nouvelle source documentaire dans la KB : création du dossier source,
téléchargement ou scraping, conversion, indexation QMD, création de la fiche `docs/sources/`.

## Argument
URL ou identifiant de la source à ajouter. Si l'argument est absent, demander à
l'opérateur de préciser l'URL et le type (PDF, page web, API JSON).

## Workflow

### 1. Identifier le type et créer le dossier

Déterminer un identifiant `id` en kebab-case : `<émetteur>-<sujet>` (ex : `cre-turpe7-hta-bt`).

Créer la structure du dossier :
```bash
mkdir -p sources/<id>/md
# Si PDF :
mkdir -p sources/<id>/pdf
```

### 2. Acquérir le contenu

**PDF :**
```bash
curl -sL "<url>" -o sources/<id>/pdf/<id>.pdf
uv run python scripts/pdf_to_md.py sources/<id>/pdf/<id>.pdf sources/<id>/md/<id>.md
qmd update -c sources
```

**Page web statique :** récupérer avec WebFetch et sauvegarder dans `sources/<id>/md/<sujet>.md`
avec le frontmatter obligatoire (`source_url`, `scraped_date`, `notes: ""`).
```bash
qmd update -c sources
```

**Page web dynamique (JS) :**
```bash
uv run python scripts/scrape_with_playwright.py <url> sources/<id>/md/<sujet>.md
qmd update -c sources
```

**API JSON** : télécharger le JSON, générer le markdown avec un script dédié.
```bash
qmd update -c sources
```

### 3. Lire et analyser le contenu
Utiliser `qmd get` ou `Read` pour comprendre :
- Objet du document (périmètre, émetteur, date)
- Sections / chapitres principaux
- Pertinence pour la KB (fourniture, agrégation, référentiel)

### 4. Créer `sources/<id>/README.md`

Contenu obligatoire :
- Tableau de métadonnées (type, émetteur, URL, version/date, cadence, topic)
- Description de la source (3-5 phrases)
- Instructions de mise à jour adaptées au type :
  - Sources one-shot : préciser qu'il n'y a pas de mise à jour périodique, et comment
    vérifier si une nouvelle version existe
  - Sources périodiques : inclure la commande exacte de scraping/téléchargement,
    et les points de vigilance spécifiques
- **Si source multi-documents** (plusieurs fichiers dans `md/`) : section
  **« Cartographie des fiches »** (tableau `md/`·`pdf/` → fiche `docs/sources/` → pattern), pour
  rendre le mapping explicite et vérifiable par `/lint-kb` (check 7).

### 5. Créer la/les fiche(s) `docs/sources/`

**Choisir le layout (cf. CLAUDE.md « Organisation des fiches sources ») via un seul test :
les documents ont-ils des cycles de validité/supersession indépendants ?**
- **P1** (mono-document) ou **P2** (corpus à cycle unique, découpage technique) → **une** fiche
  agrégée `docs/sources/<id>.md`.
- **P3** (collection de documents autonomes : chacun sa date/statut/supersession) →
  **sous-dossier** `docs/sources/<id>/` avec `index.md` (catalogue) + 1 fiche par document
  retenu, `<slug>` = basename du `md/` (pas de préfixe).

Lire `docs/sources/_template.md` avant de créer la fiche pour s'assurer que le format
est à jour. Si l'opérateur a demandé des modifications de format au cours de la session,
les reporter dans `_template.md` avant de créer la fiche.

Contenu obligatoire, généré à partir de la lecture du contenu acquis à l'étape 2-3 :
- **Front-matter de validité** (en tête de fiche, cf. `_template.md`) : `source_id`,
  `statut` (par défaut `en-vigueur` ; `projet` si consultation/non encore applicable),
  `date_publication`, `remplace`/`remplace_par`, `validite`. **Supersession** : si cette
  source remplace un dispositif décrit par une source existante, renseigner
  `remplace: [ancien_id]` ici **et** poser le `remplace_par: [nouvel_id]` réciproque dans la
  fiche de l'ancienne source (et y passer son `statut` à `obsolete`/`partiellement-obsolete`).
- Tableau de métadonnées (type, émetteur, URL, version/date, cadence, ID)
- **Périmètre** : 3-5 phrases sur ce que couvre la source
- **Résumé des sections clés** : pour chaque partie importante, ce qu'on y trouve
  (pas juste le titre — décrire le contenu et les chiffres clés)
- **Articles KB associés** : liens vers les pages `docs/` qui s'appuient sur cette source
- **Notes de mise à jour** : tableau avec la date d'ajout

Mettre à jour `docs/sources/index.md` en ajoutant une ligne au tableau.

Ajouter l'entrée dans `docs/sources/.pages` sous la clé `nav:` pour que la page
apparaisse dans la navigation MkDocs.

### 6. Vérifier le build MkDocs
```bash
uv run mkdocs build --strict 2>&1 | grep -E "WARNING|ERROR" | grep -v "git-revision"
```

### 7. Commiter
```bash
git add sources/<id>/ docs/sources/<id>.md docs/sources/index.md
git commit -m "feat: source <id> — <description courte>"
```

Logger dans `log.md` :
```
## [YYYY-MM-DD] ingest | <id> — <description courte>
```
