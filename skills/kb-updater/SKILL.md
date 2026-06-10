# Skill : Mise à jour de la base de connaissances

## Objectif
S'assurer que chaque article wiki `docs/` couvre **complètement** le périmètre décrit
dans son en-tête, en s'appuyant exclusivement sur les sources locales disponibles.

Les pages résumé `docs/sources/` sont gérées par `/update-sources`, pas par ce skill.

## Sources
Dans `sources/<id>/md/` pour chaque source. Les fiches `docs/sources/` sont supposées
**déjà à jour** avant d'invoquer ce skill.

Pour identifier les sources disponibles : `ls sources/*/README.md`

## Workflow

### 1. Sélection des pages KB à traiter
Lire les pages `docs/` concernées par le topic (ou toutes si non spécifié).
Pour chaque page, noter :
- le périmètre déclaré dans l'en-tête (premier paragraphe après `#`)
- les sections présentes et leur niveau de complétude
- les blocs `??? warning "Source à vérifier"` existants (affirmations en attente de citation)

### 2. Inventaire des sources pertinentes
Pour chaque page KB, rechercher les sources locales couvrant son périmètre :

```bash
qmd search -c sources "[concept clé]" --json   # retrouver les passages pertinents
qmd search -c kb "[concept clé]" --json        # voir ce qui est déjà dans la KB
```

Utiliser `Read` ou `qmd get [docid]` pour lire les passages complets avant de citer.

> **Note** : utiliser exclusivement `qmd search --json` (BM25, sans modèle LLM).

### 3. Évaluation des écarts et validation opérateur

Pour chaque écart constaté entre le périmètre déclaré et le contenu actuel :

- **Contenu sourcé et clairement dans le périmètre** → rédiger directement (étape 4).
- **Contenu dont l'appartenance au périmètre est incertaine** → poser la question à
  l'opérateur avant d'écrire : *« La page X déclare couvrir [périmètre]. Dois-je y
  inclure [aspect Y] ? »* Ne pas écrire sans confirmation.
- **Contenu hors périmètre évident** → ne pas inclure, signaler en fin de session.

Ne jamais inférer qu'un aspect doit être inclus à partir de ses propres connaissances :
uniquement ce que les sources locales documentent **et** ce que l'en-tête de la page
couvre explicitement.

### 4. Mise à jour des articles KB
Modifier les pages `docs/` concernées. **Périmètre strict** : uniquement les articles
wiki hors `docs/sources/` — les pages résumé de sources sont gérées exclusivement par
`/update-sources`.

#### Convention de citation obligatoire

Chaque section (H3) doit se terminer par un bloc collapsible indiquant la source
du contenu. Format strict :

```markdown
??? quote "Source — [ID source] · [Chapitre ou section du document]"
    > Citation intégrale ou extrait du passage source justifiant le contenu.
```

- **ID source** : identifiant du dossier dans `sources/` (ex : `rte-regles-marche`,
  `cre-deliberations`, `legifrance-code-energie`)
- **Chapitre / section** : titre exact ou référence (ex : `RM 1 V02 — §3.2.1`,
  `Code de l'énergie — Art. L337-7`, `Délibération n°2026-69 — Section 3.1`)
- **Citation** : extrait textuel fidèle, en blockquote Markdown (`> `)

Pour les références ponctuelles à une norme (article de loi, décret), une citation
inline suffit : *(Code de l'énergie, art. L337-7)* — sans bloc collapsible.

Si une section agrège plusieurs sources, utiliser plusieurs blocs `??? quote` distincts.

**Ne jamais rédiger une affirmation sur le marché de l'électricité sans la sourcer.**
Utiliser `qmd get [docid]` pour récupérer le texte exact avant de citer.

Si une affirmation ne peut pas être sourcée immédiatement (source absente de la base),
la signaler avec un bloc collapsible après le paragraphe, contenant une piste de
vérification :

```markdown
Texte du paragraphe non encore sourcé.

??? warning "Source à vérifier"
    Piste : **[Nom de la source externe]** — [référence précise (article, section, URL)]
```

Ces blocs sont détectés par `/lint-kb` (check 10) et constituent une dette à résorber.
Ne **jamais** utiliser l'ancien format `<!-- TODO: source -->`.

#### Exceptions à la citation externe
Le format `??? warning "Source à vérifier"` ne vaut **que** pour un **manque factuel**
(fait marché/données/réglementation sans source locale). Deux classes de contenu
n'appellent **pas** de `??? quote` ni de bloc warning :

- **Méthode interne** (prévision, optimisation, pricing, marge — math/logique) : la rédiger
  dans un bloc `!!! abstract "Dérivation"` (prémisses sourcées en `??? quote` · hypothèses ·
  dérivation), ou sur une page entière `nature: methodologie`. Voir CLAUDE.md « Contenu
  méthodologique ». Math/logique sans citation ; mais tout **fait marché** dans le bloc reste
  en « Prémisses sourcées ».
- **Descriptif opérationnel** (le déroulé de ce que fait l'acteur) : narration du processus,
  sans citation.

#### Source la plus récente en vigueur
Avant d'affirmer un fait **au présent**, vérifier le front-matter de la fiche `docs/sources/`
(`statut`, `date_publication`, `remplace_par`) et citer la source la **plus récente en
vigueur** — pas la plus lisible. Ne pas citer une section `obsolete` ; suivre les liens de
supersession (gare à la *suppression-par-silence*). La gestion des fiches `docs/sources/` et
des liens `remplace`/`remplace_par` revient à `/update-sources` et `/add-source`.

### 4. Changelog

Le changelog `docs/changelog/[année].md` est destiné aux **lecteurs de la KB** : il ne
documente que les évolutions réglementaires ou de marché (nouveaux textes, nouvelles
versions de règles, abrogations). **Ne jamais y consigner** :
- des opérations techniques de mise à jour de la base (→ `log.md`)
- des alertes de version ou des instructions pour l'opérateur
- des événements sans portée réglementaire (re-upload sans changement de fond, etc.)

N'ajouter une entrée que si un changement réglementaire ou de marché est effectivement
reflété dans les articles KB. Format :

```markdown
### [Référence du texte] — [Date de prise d'effet]

**Nature** : Modification / Nouvelle publication / Abrogation
**Source** : [lien officiel]()
**Pages KB concernées** : [page1](../lien), [page2](../lien)

Description concise du changement et de son impact opérationnel.
```

### 5. Sources manquantes

Au cours de la lecture des sources (étapes 1-2), relever les références à des documents
externes qui ne sont **pas encore dans `sources/`** : textes réglementaires cités, guides
publiés par RTE/CRE/Enedis, arrêtés, décrets, délibérations, normes techniques, etc.

Ne retenir que les références **explicitement mentionnées dans les sources locales** —
ne pas compléter avec ses propres connaissances.

En fin de session, signaler à l'opérateur la liste des sources manquantes identifiées,
sous forme de tableau :

| Document mentionné | Mentionné dans | Pertinence estimée |
|---|---|---|
| … | `sources/<id>/md/<fichier>` | … |

Ne pas créer ces sources automatiquement — l'opérateur décide s'il veut les intégrer
via `/add-source`.

### 6. Finalisation
```bash
uv run mkdocs build 2>&1 | grep -E "^(ERROR|WARNING)" | grep -v git-revision
```

Logger dans `log.md` :
```
## [YYYY-MM-DD] update | [description courte du changement]
```
