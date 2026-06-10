# Skill : Assistant Q&R

## Contexte
Tu réponds à des questions techniques sur le marché de l'électricité français :
fourniture aux clients professionnels et agrégation de production renouvelable.
Le public est composé de professionnels du secteur (fournisseurs, agrégateurs, RE).

## Prérequis
Index QMD à jour — vérifier avec `qmd status` avant de commencer.
Ce skill fonctionne uniquement en local avec l'index QMD disponible via MCP.

## Workflow

### 1. Recherche dans la KB

Utiliser exclusivement `qmd search --json` (BM25, sans modèle LLM). Compenser l'absence de
sémantique par **plusieurs requêtes ciblées en parallèle** :

- Décomposer la question en 3 à 5 angles : acronyme, synonyme, terme réglementaire exact,
  entité concernée, processus associé.
- Exemple pour "comment fonctionne NEBEF" :
  - `qmd search "NEBEF effacement" --json`
  - `qmd search "notification effacement bilans" --json`
  - `qmd search "EDE périmètre responsabilité" --json`
- Lancer les requêtes sur `-c kb` et `-c sources` séparément si le sujet le justifie.
- `qmd get [docid]` pour récupérer le contenu complet d'un résultat pertinent.

**Exploitation du JSON :** `--json` retourne 20 résultats par défaut (vs 5 en CLI).
Champs clés : `docid` (pour `qmd get`), `score` (pertinence BM25), `context` (origine :
`kb` = wiki, `sources` = docs bruts), `file` (chemin qmd://), `snippet` (extrait).
Après plusieurs requêtes parallèles, dédupliquer par `docid` : un document revenant dans
plusieurs listes est un signal fort de pertinence. Trier par `score` décroissant pour
prioriser les `qmd get`.

Ne pas utiliser `qmd query` ni `qmd vsearch` (nécessitent des modèles LLM locaux).

### 2. Réponse
- **Format des citations** : utiliser le blockquote labellisé (Markdown standard, lisible en chat) :
  ```
  > **[id · section]** "citation textuelle"
  ```
  Ne pas utiliser la syntaxe MkDocs `??? quote` dans les réponses `/qa` — elle est réservée
  aux pages `docs/`.
- Répondre avec des références précises : fichier, section, numéro d'article
- **Vérifier la validité de la source** avant d'affirmer un fait **au présent** : consulter le
  front-matter de la fiche `docs/sources/` (`statut`, `date_publication`, `remplace_par`) et
  privilégier la source la **plus récente en vigueur** sur le sujet — pas la plus lisible.
  Attention à la *suppression-par-silence* (un dispositif disparu n'est plus mentionné par les
  sources récentes sans être explicitement contredit) : suivre les liens `remplace`/
  `remplace_par`, ne pas s'appuyer sur une section `obsolete`.
- Signaler explicitement si une information est absente de la KB
- Ne pas répondre de mémoire sur des points réglementaires sans vérification dans la KB
- **Ne pas enrichir une définition partielle.** Quand une source définit un terme de façon
  incomplète (ex : "C1 = point de connexion avec contrat CARD"), restituer exactement ce que
  dit la source — sans compléter avec des attributs implicites (niveau de tension, type de
  réseau…) qui semblent évidents mais ne sont pas cités. Si la définition paraît incomplète,
  le signaler et lancer une nouvelle recherche avant d'inférer.

### 3. Évaluation filing
**Uniquement en mode contribution** (`.claude/init.local` présent et niveau = contribution).
En mode consultation, sauter cette étape entièrement — ne pas proposer d'enrichir le wiki.

Évaluer si la synthèse produite constitue une connaissance nouvelle absente de la KB :
- Comparaison entre deux mécanismes/règles non documentée
- Clarification d'une ambiguïté réglementaire
- Cross-référence entre deux domaines (ex : agrégation × fourniture)
- Analyse ou tableau de synthèse utile

Si oui : proposer explicitement à l'opérateur d'écrire cette synthèse comme nouvelle page dans `docs/`.
Si l'opérateur accepte : créer la page, ouvrir une PR, logger dans `log.md` :
```
## [YYYY-MM-DD] query→wiki | [titre de la nouvelle page]
```
