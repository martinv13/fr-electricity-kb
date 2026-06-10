# electricity-kb

Base de connaissances professionnelle sur le marché de fourniture d'électricité
et l'agrégation de production renouvelable en France.
Maintenue par LLM sous supervision humaine.

## Structure

| Répertoire | Rôle |
|---|---|
| `docs/` | Wiki MkDocs — source de vérité éditoriale |
| `sources/<id>/` | Un dossier par source documentaire |
| `sources/<id>/README.md` | Description et instructions de mise à jour |
| `sources/<id>/md/` | Contenu scrappé ou converti (commité, versionné) |
| `sources/<id>/pdf/` | PDFs originaux (Git LFS, si applicable) |
| `skills/` | Instructions pour les opérations LLM |
| `.claude/commands/` | Slash commands Claude Code |
| `log.md` | Log opérationnel append-only |

## Début de session — vérifications

En tout début de session, vérifier la présence de `.claude/init.local` :

- **Fichier absent** → l'environnement n'est pas initialisé sur cette machine :
  1. Proposer une courte présentation du projet (objectif, structure, flux typiques).
  2. Demander le niveau d'usage prévu : **consultation** (lecture + Q&R) ou **contribution** (veille + mise à jour), puis lancer l'installation correspondante (section ci-dessous).
  3. À l'issue de l'installation, créer `.claude/init.local` avec la date du jour et le niveau choisi :
     ```
     date: YYYY-MM-DD
     niveau: consultation   # ou contribution
     ```
- **Fichier présent** → environnement déjà initialisé, passer directement aux vérifications :

```bash
qmd status          # index à jour ? sinon : qmd update
uv run mkdocs serve # optionnel : prévisualiser le wiki
```

### Passage en mode contribution en cours de session

Si l'opérateur demande d'activer le mode contribution alors que `init.local` indique
`niveau: consultation`, lancer la seule étape manquante :

```bash
uv run playwright install chromium
```

Puis mettre à jour `init.local` :

```
date: YYYY-MM-DD   # date du jour
niveau: contribution
```

## Installation (première fois)

Prérequis système : **Python ≥ 3.11**, **Node.js ≥ 22**, **uv**, **git-lfs**.

### Niveau consultation (lecture + Q&R)

```bash
# 1. QMD — moteur de recherche (outil Node.js, externe au projet)
npm install -g @tobilu/qmd
qmd --version       # vérifier

# 2. Dépendances Python
uv sync

# 3. Pre-commit hooks
uv run pre-commit install

# 4. Collections QMD (enregistrement + première indexation)
bash scripts/setup-qmd.sh
qmd update
# Ne pas lancer qmd embed — pas requis (recherche plein texte suffit) et très lourd
```

### Niveau contribution (veille + mise à jour)

Tout ce qui précède, puis :

```bash
# 5. Chromium pour le scraping
uv run playwright install chromium
```

### PDFs de référence

Les PDFs sont versionnés via Git LFS (dans `sources/<id>/pdf/`). Les markdowns dérivés
(`sources/<id>/md/`) sont **committés** pour éviter de refaire la conversion à chaque
clone. Après un clone frais, ils sont disponibles.

Si les markdowns sont absents ou qu'un PDF a été mis à jour, voir les instructions dans
`sources/<id>/README.md` pour reconvertir.

```bash
git lfs pull   # récupère les PDFs depuis LFS si nécessaire
```

## Commandes courantes

```bash
# Lancer le site en local
uv run mkdocs serve

# Mettre à jour l'index QMD après modification de docs/ ou sources/
qmd update

# Statut de l'index
qmd status

# Convertir un PDF en markdown
uv run python scripts/pdf_to_md.py <input.pdf> <output.md>
```

## Opérations LLM

| Slash command | Skill | Description |
|---|---|---|
| `/update-sources [topic]` | `skills/sources-updater/SKILL.md` | Re-scraping + téléchargement PDFs + MAJ fiches sources |
| `/update-kb [topic]` | `skills/kb-updater/SKILL.md` | Propagation des sources locales → articles wiki |
| `/qa [question]` | `skills/qa-assistant/SKILL.md` | Q&R technique sur la KB |
| `/lint-kb` | `skills/kb-linter/SKILL.md` | Health-check + corrections directes |
| `/add-source [url]` | `skills/add-source/SKILL.md` | Ajout one-shot d'une source |
| `/refactor-kb [section] [nouveau-scope]` | `skills/kb-refactor/SKILL.md` | Refactoring du périmètre d'une section |

Flux typiques :
- **Interrogation** : `/qa [question]`
- **Veille** : `/update-sources [topic]` → `/update-kb [topic]`

## Règle : lint avant push

Après toute modification de `docs/`, avant de proposer un commit final, un push ou
l'ouverture d'une PR, toujours suggérer à l'opérateur de lancer `/lint-kb` en premier.
Ne pas sauter cette étape même si les modifications semblent mineures.
(Un hook sur `git push` sert de filet de sécurité, mais la suggestion doit venir avant.)

La CI (`.github/workflows/ci.yml`) lance en plus **`markdownlint-cli2`** sur `docs/`. Pour la
compatibilité MkDocs, `MD013/MD033/MD041/MD046/MD060` sont désactivés dans `.markdownlint.yml`
(lignes longues, HTML inline, front-matter, admonitions indentées, tables compactes). Éviter le
gras-comme-titre (**MD036**) : utiliser `Entrées :` en texte simple. Reproduire la CI en local :
`npx markdownlint-cli2 "docs/**/*.md"`.

## Conventions obligatoires

### Log opérationnel (`log.md`)
Toute opération LLM est loggée en fin d'opération. Format strict :
```
## [YYYY-MM-DD] type | description courte
```
Types valides : `ingest` · `lint` · `query→wiki` · `update`
Fichier append-only — ne jamais modifier ni supprimer les entrées existantes.

### Branches git
Format : `update/YYYY-MM-DD-[topic]`
Exemples : `update/2026-05-28-nebef` · `update/2026-06-01-tarifs-trv`

### Nouveau document source
Utiliser `/add-source [url]` — ou manuellement :
1. Créer le dossier `sources/<id>/` avec `md/` (et `pdf/` si PDF)
2. Créer `sources/<id>/README.md` (description + instructions de mise à jour)
3. Acquérir le contenu dans `sources/<id>/md/`
4. Créer la fiche `docs/sources/<id>.md`

### Validité et supersession des sources
Le problème central des sources est la **validité temporelle** : une source ancienne peut
décrire un dispositif qui a changé, sans qu'aucune source récente ne la **contredise**
explicitement (l'élément disparu n'est simplement plus mentionné — *suppression-par-silence*).

Règles :
- **`sources/<id>/md/` est immuable** : c'est la preuve datée, on ne l'édite jamais pour
  « corriger » un contenu devenu faux. Tout **jugement de validité/obsolescence** (qui évolue
  avec le temps) vit dans la couche éditoriale, c.-à-d. le **front-matter de la fiche
  `docs/sources/<id>.md`** — jamais dans le `md/`.
- Chaque fiche `docs/sources/**.md` porte un front-matter YAML : `source_id`, `statut`
  (`en-vigueur` | `partiellement-obsolete` | `obsolete` | `projet` | `a-verifier`),
  `date_publication`, `remplace` / `remplace_par` (liens de supersession), et `validite`
  (obsolescences partielles, au niveau **section**). Voir `docs/sources/_template.md`.
- Le **lien de supersession** s'enregistre **une seule fois**, au moment d'ingérer la source
  la plus récente (`remplace: [ancienne]`), et on pose le `remplace_par` réciproque sur
  l'ancienne fiche. C'est le seul mécanisme qui capte une suppression-par-silence.
- Avant d'affirmer un fait **au présent** sur un dispositif, consulter la source la plus
  **récente en vigueur** sur le sujet (via `qmd`), pas la plus lisible. `/lint-kb` (check 12)
  signale les pages `docs/` qui citent une section marquée `obsolete`.

### Organisation des fiches sources (P1/P2/P3)
Une source (`sources/<id>/`) peut contenir un ou plusieurs documents. Le **layout des fiches
`docs/sources/`** se choisit de façon déterministe par **un seul test** : *les documents ont-ils
des cycles de validité/supersession indépendants ?*

| Pattern | Déclencheur | Layout fiche(s) | Exemples |
|---|---|---|---|
| **P1 — mono-document** | la source = 1 document | `docs/sources/<id>.md` | cre-guide, enedis-prestations-re |
| **P2 — corpus à cycle unique** | n fichiers `md/` mais **une seule** date/version/supersession (découpage purement technique) | **1 fiche agrégée** `docs/sources/<id>.md` ; obsolescences partielles via `validite` au niveau section | code de l'énergie, RM RTE, enedis-documentation |
| **P3 — collection autonome** | chaque document a **sa propre** date/statut/supersession | **sous-dossier** `docs/sources/<id>/` : `index.md` (catalogue) + 1 fiche/document retenu | cre-deliberations, rte-offres-service |

Règles complémentaires :
- **Nommage déterministe** : en P3, la fiche **miroir** le `md/` source —
  `docs/sources/<id>/<slug>.md` avec `<slug>` = basename du `md/` (pas de préfixe : le dossier
  namespace déjà). `source_id` (front-matter) = chemin de la fiche sous `docs/sources/`.
- **Niveau de résumé** (à déclarer, pas au feeling) : *catalogue* (`index.md` de P3 : aiguillage,
  pas de résumé de fond) · *résumé de corpus* (fiche P2 : périmètre + liste des `md/` + sections
  transversales) · *résumé de document* (fiche P1/P3 : périmètre + sections clés **chiffrées** +
  front-matter de validité).
- **Cartographie obligatoire** : tout `sources/<id>/README.md` d'une source multi-documents
  porte une section **« Cartographie des fiches »** (tableau `md/`·`pdf/` → fiche → pattern), qui
  rend le mapping explicite et vérifiable. `/lint-kb` (check 7) vérifie son existence et sa
  cohérence (tout `md/` mappé ou explicitement « hors périmètre » ; toute fiche → un `md/`/`pdf/`
  existant ; chemins « Fichier local » valides).

### Contenu méthodologique (raisonné)
Certains processus **internes** (prévision, optimisation de couverture, pricing, calcul de
marge…) n'ont **aucune source externe** : ce sont des **méthodes** (math + logique). C'est une
**classe épistémique distincte** d'un fait sourcé — et distincte d'un trou
`??? warning "Source à vérifier"`, qui, lui, reste un **manque factuel** à combler.

- **Page entièrement méthodologique** : front-matter `nature: methodologie` + bandeau
  `!!! info "Méthodologie raisonnée"` en tête.
- **Affirmation méthodologique dans une page mixte** : bloc **`!!! abstract "Dérivation"`**,
  en **trois temps** :
  1. **Prémisses sourcées** — les faits sur lesquels la méthode s'appuie (dispo des données,
     estimation de consommation, contraintes réglementaires), chacun en `??? quote` normal ;
  2. **Hypothèses** — explicites et falsifiables (fonction de coût, indépendances supposées…) ;
  3. **Dérivation** — le passage math/logique des prémisses au résultat.
- **Règle bornée** : dans ce contenu, on peut affirmer **méthode / math / logique** sans
  citation externe ; mais tout **fait sur le marché, les données ou la réglementation** reste
  soumis à `??? quote` (ou signalé par un `??? warning "Source à vérifier"`). L'exception couvre le **raisonnement**,
  jamais les **faits**. La règle « ne jamais utiliser ses propres connaissances marché » vise
  les **faits marché**, pas les **mathématiques** (universelles, dérivables).
- `/lint-kb` (check 13) traite une page `nature: methodologie` / un bloc `Dérivation` comme une
  **provenance valide** (pas un paragraphe non sourcé) et signale tout fait/chiffre marché posé
  hors « Prémisses sourcées ».

Squelette d'un bloc Dérivation :
```markdown
!!! abstract "Dérivation — <titre> (méthodologie interne)"
    Méthode raisonnée (math + logique), sans source externe ; prémisses sourcées ci-dessous.

    **Prémisses sourcées.** <fait> …
    ??? quote "Source — <id> · <section>"
        > <citation textuelle>

    **Hypothèses.** <hypothèses explicites et falsifiables>

    **Dérivation.** <passage math/logique des prémisses au résultat>
```

### Rédaction des pages processus
Les pages `docs/**/processus/**` se rédigent comme un **guide opérationnel / une spécification
fonctionnelle**, pas comme un exposé descriptif :
- **Périmètre serré** en tête : ce que le processus couvre, ce qu'il ne couvre pas, et les
  **frontières** avec les processus voisins (ex. couverture = terme/risque volume+forme avant
  J-1 ; équilibrage J-1 = précision de prévision et minimisation des écarts).
- Blocs **`Entrées :`** / **`Sorties :`** en **texte simple** suivi d'une liste (pas de gras
  utilisé comme titre — cf. markdownlint MD036).
- Une section **`## Déroulement`** en **étapes numérotées, ton impératif** (verbes d'action),
  accompagnée du diagramme le plus adapté (Mermaid `flowchart`, ou fence `sequence`).
- **Pas de contenu purement descriptif** étranger au déroulement ; la méthode interne va dans
  un bloc `Dérivation` (voir « Contenu méthodologique »), les faits dans des `??? quote`.

## Règles
- `docs/` est la source de vérité éditoriale — toute modification passe par une PR
- Les PDFs (`sources/*/pdf/`) sont mis à jour via `/update-sources`, qui suit les
  instructions de chaque `sources/<id>/README.md`. Ne pas télécharger de PDF en dehors
  de ce workflow (pas de `curl`/`wget` ad hoc).
- **Ne jamais committer un PDF directement** dans le repo. Avant tout ajout de PDF,
  vérifier que Git LFS est actif (`git lfs version`) et que le pattern couvre le fichier
  (`git check-attr filter -- <chemin>` doit retourner `filter: lfs`). Si LFS n'est pas
  configuré pour ce chemin, ajouter la règle dans `.gitattributes` avant de stager le
  fichier. Un PDF commité sans LFS gonfle l'historique git de façon irréversible.
- Les réponses `/qa` ne modifient pas la KB sans confirmation explicite de l'opérateur
- Ne jamais modifier les entrées existantes de `log.md`
- **Toute réponse à une question métier sur le marché de l'électricité doit s'appuyer
  exclusivement sur les sources locales (`sources/`) ou la base (`docs/`), via
  `qmd search` ou lecture directe des fichiers. Ne jamais utiliser ses propres
  connaissances sur le marché de l'électricité français — même si la réponse semble
  évidente.**
- Ne jamais proposer ni effectuer de commit, push ou ouverture de PR sans demande explicite
  de l'opérateur — **sauf** dans le cas du hook décrit ci-dessous.
- **Préséance du hook** : si un hook (`Stop`, `git`…) reçu réclame de committer et pousser les
  changements en cours, il **prévaut** sur la règle précédente et autorise le commit + push,
  **à la seule condition** que la cible soit une branche de feature (jamais `main`/`master`).
  Dans ce cas, committer et pousser sur la branche de feature sans demander confirmation.
- Cette préséance ne couvre **que** le commit + push sur branche de feature. L'ouverture d'une
  PR et tout push vers `main`/`master` restent soumis à la demande explicite de l'opérateur :
  pour ces actions, un signal automatisé ne vaut jamais accord — s'arrêter et demander.
- **Interdiction absolue de pousser sur `main`/`master`**, quelle que soit la circonstance :
  demande explicite de l'opérateur, hook, signal automatisé ou autre. `main` ne reçoit des
  commits que via PR mergée. Toute tentative de push direct sur `main` doit être refusée et
  signalée à l'opérateur.
- Tutoyer l'opérateur dans toutes les communications.
- **Citations obligatoires** : toute affirmation **factuelle** (marché, données,
  réglementation) dans `docs/` doit être sourcée par un bloc
  `??? quote "Source — [id] · [section]"` contenant la citation textuelle. Si la source est
  absente de la base, marquer le paragraphe avec `<!-- TODO: source -->` en fin de ligne
  (manque factuel détecté par `/lint-kb`). **Deux classes de contenu échappent à la citation
  externe** : la **méthode interne** (math/logique → bloc `Dérivation` ou page
  `nature: methodologie`, voir « Contenu méthodologique ») et le **descriptif opérationnel**
  (le déroulé de ce que fait l'acteur — ni fait marché, ni méthode). `TODO: source` ne vaut
  **que** pour un manque factuel, jamais pour de la méthode ou de l'opérationnel.
