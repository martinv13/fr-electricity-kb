# fr-electricity-kb

Base de connaissances sur la fourniture d'électricité en France et l'agrégation de production
renouvelable. Maintenue par LLM sous supervision humaine (processus librement inspiré du pattern
[LLM wiki](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f)).

## Principe

Le contenu est organisé en wiki MkDocs (`docs/`), qui peut être consulté directement sous forme de
[site web](http://fr-electricity-kb.s3-website.eu-central-1.amazonaws.com/). L'agent IA peut aussi le consulter, ainsi que les sources, pour répondre à des questions
spécifiques. Le wiki est enrichi via des opérations LLM semi-automatisées.

Le contenu du wiki ainsi que les réponses de l'agent s'appuient uniquement sur les sources présentes
dans le repo, ce qui assure la traçabilité des réponses. L'agent aide aussi l'opérateur à effectuer
les mises à jour des sources en vérifiant l'existence de nouvelles versions.

La recherche dans les source et dans le wiki s'appuie sur [QMD](https://github.com/toblu/qmd), un
moteur d'indexation local en BM25 (plein texte, sans modèle LLM).

## Prérequis

- [Claude Code](https://claude.ai/code) — CLI utilisé pour toutes les opérations LLM
- Python ≥ 3.11
- [uv](https://docs.astral.sh/uv/getting-started/installation/)
- Node.js ≥ 22 (ou Bun)
- QMD (voir ci-dessous)
- **Clés d'API** pour le mode contribution (à renseigner dans `.env`, voir `.env.example`) :
  - `MISTRAL_API_KEY` — conversion PDF → markdown

## Installation

Il suffit d'ouvrir le projet dans Claude Code et de demander : **« initialise le projet »**.
Claude détecte l'absence de `.claude/init.local`, propose une présentation, demande le niveau
d'usage (consultation ou contribution) et lance les étapes correspondantes.

Les étapes manuelles sont documentées ci-dessous pour référence.

### 1. QMD

```bash
# Avec npm
npm install -g @tobilu/qmd

# Ou avec Bun
bun install -g @tobilu/qmd
```

Vérifier l'installation :

```bash
qmd --version
```

### 2. Dépendances du projet

```bash
# Dépendances Python
uv sync

# Binaires navigateur pour le scraping (Chromium)
uv run playwright install chromium

# Pre-commit hooks
uv run pre-commit install

# Collections QMD
bash scripts/setup-qmd.sh

# Première indexation
qmd update
```

## Consultation du wiki

```bash
# Site de documentation en local → http://127.0.0.1:8000
uv run mkdocs serve
```

## Opérations LLM (Claude Code)

### Consultation

| Commande | Description |
|---|---|
| `/qa [question]` | Répond à une question technique en s'appuyant sur les sources et le wiki |

### Contribution (veille et mise à jour)

| Commande | Description |
|---|---|
| `/update-sources [topic]` | Re-scrape les pages web et télécharge les nouvelles versions des PDFs |
| `/update-kb [topic]` | Met à jour le wiki à partir des sources locales, ouvre une PR |
| `/add-source [url]` | Intègre une nouvelle source documentaire |
| `/lint-kb` | Health-check du wiki : sources obsolètes, claims non sourcés, cohérence |
| `/refactor-kb [section] [scope]` | Redéfinit le périmètre d'une section du wiki |

### Flux typiques

**Interrogation :** `/qa [question]`

**Veille :** `/update-sources [topic]` → `/update-kb [topic]`

**Nouvelle source :** `/add-source [url]` → `/update-kb [topic]`

## Licence

Le contenu original de ce dépôt (`docs/`, `skills/`, scripts et outillage) est distribué
sous licence **Apache 2.0** (voir `LICENSE`).

Les documents sources reproduits dans `sources/` restent la propriété de leurs auteurs
respectifs (CRE, Enedis, RTE, Légifrance…). Les documents réglementaires issus de
Légifrance sont sous [Licence Ouverte Etalab 2.0](https://www.etalab.gouv.fr/licence-ouverte-open-licence) ;
les documents des opérateurs de réseau sont publics mais sans licence explicite connue —
ils sont reproduits ici à titre informatif.
