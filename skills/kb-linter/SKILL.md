# Skill : Lint de la base de connaissances

## Objectif
Health-check périodique avec corrections directes des problèmes simples.

**Deux niveaux de traitement :**
- **Correction directe** : liens cassés, ancres invalides, descriptions de périmètre
  manquantes ou trop courtes, pages `docs/sources/` manquantes, descriptions d'index
  incohérentes avec leurs sous-pages. Corriger sans demander de confirmation.
- **Signalement uniquement** : contradictions factuelles, contenus hors-périmètre
  substantiels, claims potentiellement périmés. Inclure dans le rapport, ne pas modifier.

## Opérations

### 1. Pages orphelines
Lister les fichiers `docs/**/*.md` sans lien entrant depuis d'autres fichiers `docs/`.
Exclure de la vérification : `docs/index.md`, `docs/sources/index.md`, `docs/changelog/index.md`,
`docs/sources/_template.md` (gabarit), et les pages d'index de section référencées via la
navigation `.pages` (awesome-pages) plutôt que par lien markdown.

### 2. Claims potentiellement périmés
Rechercher dans `docs/` les références datées (ex : "arrêté du", "délibération n°", "version X").
Croiser avec `docs/changelog/` pour identifier si un texte plus récent existe sur le même sujet.
Signaler les pages non modifiées depuis plus de 6 mois.

### 3. Contradictions
Plusieurs `qmd search -c kb "[concept]" --json` (termes, synonymes, acronymes) pour identifier les pages traitant du même sujet.
Relever les incohérences factuelles (règles différentes pour le même mécanisme, dates contradictoires).

### 4. Concepts sans page dédiée
Identifier les termes métier apparaissant fréquemment dans `docs/` (≥ 3 occurrences) sans fichier dédié.

### 5. Cross-références manquantes
Pour chaque page, vérifier que les concepts liés pointent vers les pages existantes.

### 6. Évolutions prospectives échues
Lister les fichiers `docs/*/evolutions/*.md` (hors `index.md`) qui mentionnent une date
de prise d'effet dépassée (rechercher les patterns `YYYY-MM-DD`, "entrée en vigueur", "applicable à partir").
Signaler ces pages : l'évolution attendue doit être vérifiée et, si réalisée, l'entrée
doit être clôturée et un entrée ajoutée dans `docs/changelog/`.

### 7. Cohérence sources
Vérifier que chaque dossier `sources/*/` a une fiche dans `docs/sources/`.
Vérifier que chaque fichier `sources/*/md/*.md` est référencé dans au moins une page `docs/sources/`.

**a. Chemins « Fichier local » valides** — *correction directe* : tout chemin `sources/...`
cité dans une fiche `docs/sources/**.md` doit exister (attrape les chemins périmés, p. ex.
un ancien `sources/scraped/<provider>/...` après réorganisation) :
```bash
grep -rhoE 'sources/[A-Za-z0-9-]+/(md|pdf)/[^`) ]+' docs/sources --include='*.md' \
  | sed 's/[.,)]*$//' | sort -u | while read p; do [ -e "$p" ] || echo "ABSENT: $p"; done
grep -rl 'sources/scraped/' docs/ --include='*.md'   # chemin pré-réorganisation, ne doit plus exister
```

**b. Layout P1/P2/P3 et cartographie** (cf. CLAUDE.md « Organisation des fiches sources ») :
- Une source **multi-documents** traitée en **P3** doit utiliser un **sous-dossier**
  `docs/sources/<id>/` avec `index.md` (pas de fiches plates préfixées au top-level).
- Tout `sources/<id>/README.md` d'une source multi-documents doit porter une section
  **« Cartographie des fiches »**, et elle doit être **cohérente avec le réel** :
  - chaque `sources/<id>/md/*.md` est soit mappé à une fiche, soit listé « hors périmètre KB » ;
  - chaque fiche du sous-dossier remonte à un `md/`/`pdf/` existant.
```bash
for d in sources/*/; do
  n=$(find "$d/md" -name '*.md' 2>/dev/null | wc -l)
  [ "$n" -gt 1 ] && { grep -q 'Cartographie des fiches' "$d/README.md" 2>/dev/null \
    || echo "README sans Cartographie: $d ($n md)"; }
done
```
Signaler les écarts ; corriger directement la cartographie quand le mapping est non ambigu.

### 8. Cohérence périmètre des pages
Chaque page `docs/` doit commencer par une description de son périmètre (premier
paragraphe après le titre `#`). Vérifier :

1. **Description présente** : signaler les pages dont le premier paragraphe est absent
   ou réduit à moins de 20 mots.

2. **Hors sujet** : pour chaque section non-stub, rechercher via `qmd search -c kb --json`
   si le contenu aborde des sujets non mentionnés dans la description de la page.
   Croiser avec les descriptions des pages `index.md` parentes pour détecter les
   contenus qui appartiendraient plutôt à une autre section ou sous-section.
   Exemple de signaux : une page "Processus GRD" qui contient des règles tarifaires
   GRT ; une page "Agrégation" qui décrit des mécanismes d'effacement consommation.

3. **Descriptions d'index incohérentes** : vérifier que les descriptions des pages
   `index.md` de chaque dossier correspondent aux sous-pages qu'elles référencent.

### 9. Fichiers `.pages` (awesome-pages)

Les fichiers `.pages` définissent la navigation MkDocs. Vérifier que chaque entrée
référencée dans `nav:` correspond à un fichier ou dossier existant :

```bash
find docs -name ".pages" | while read f; do
  dir=$(dirname "$f")
  # extraire les cibles (format "Titre: chemin" ou "chemin" seul)
  grep -E '^\s*-\s+' "$f" | sed -E 's/^[[:space:]]*-[[:space:]]+//; s/^.*:[[:space:]]+//' | while read entry; do
    [[ "$entry" == "..." || -z "$entry" ]] && continue
    [ ! -e "$dir/$entry" ] && echo "CASSÉ: $f → $entry"
  done
done
```

Corriger directement les entrées cassées :
- Dossier renommé → mettre à jour le chemin
- Dossier supprimé → supprimer l'entrée
- Nouveau dossier non listé → ajouter l'entrée

### 10. Affirmations non sourcées
Détecter les blocs de source manquante (nouveau format) et les éventuels marqueurs HTML
résiduels (ancien format, migration en cours) :

```bash
grep -rn 'warning "Source à vérifier"' docs/ --include="*.md"
grep -rn "TODO: source" docs/ --include="*.md"   # ancien format — à migrer si trouvé
```

Signaler chaque occurrence avec le fichier et le contexte. Ne pas corriger directement
(nécessite une recherche dans les sources). Indiquer dans le rapport le nombre total
de blocs en attente.

Les blocs `??? warning "Source à vérifier"` signalent un **manque factuel** (un fait
marché/réglementaire dont la source locale est absente). Une **méthode interne**
(math/logique) n'est **pas** un manque factuel : elle relève du contenu méthodologique
(check 13, bloc `Dérivation`). Si un bloc `??? warning` recouvre en réalité de la
méthodologie, le reclasser en bloc `Dérivation`.

Si un ancien `<!-- TODO: source -->` est trouvé, le convertir en `??? warning "Source à
vérifier"` avec une piste de vérification, ou signaler à l'opérateur pour migration.

### 12. Validité temporelle et supersession des sources
Chaque fiche `docs/sources/**/*.md` (hors `index.md`, `_template.md`) doit porter un
front-matter de validité (`statut`, `date_publication`, `remplace`/`remplace_par`,
`validite`). But : attraper les affirmations `docs/` qui s'appuient sur un dispositif
devenu obsolète — y compris quand aucune source récente ne le contredit explicitement
(*suppression-par-silence*).

**a. Front-matter manquant ou à vérifier** — *signalement* (backlog) :
```bash
find docs/sources -name '*.md' ! -name index.md ! -name _template.md | sort | while read f; do
  head -1 "$f" | grep -q '^---$' || echo "SANS FRONT-MATTER: $f"
done
grep -rln 'statut: a-verifier' docs/sources --include='*.md'   # fiches dont la validité reste à confirmer
```

**b. Citation d'une section/source obsolète** — *signalement prioritaire* :
Lister les fiches portant une obsolescence, puis chercher les citations correspondantes
dans `docs/`. Pour chaque fiche avec `statut: obsolete` (global) ou une entrée
`validite[].statut: obsolete`, relever son `source_id` et le `section` concerné, puis :
```bash
# fiches avec obsolescence (exclure le gabarit qui contient un exemple commenté)
grep -rlnE '^statut: obsolete|statut: obsolete$' docs/sources --include='*.md' | grep -v '_template.md'
# citations d'une section obsolète (exemple : remplacer <id> et <section> par les valeurs lues)
grep -rn 'Source — <id> · <section>' docs/ --include='*.md'
```
**Critère de réconciliation** (ne PAS re-signaler) : une page citant une section obsolète est
considérée comme *traitée* si elle gère explicitement l'obsolescence — soit le libellé de la
citation est qualifié (p. ex. contient « historique »), soit la page cite ou lie la source
`remplace_par`. Sinon, la page est à corriger : mettre l'affirmation **au passé** (régime
historique) et la rattacher à la source qui fait foi. Ne jamais corriger le sens métier sans
vérifier la source récente.

**c. Réciprocité des liens de supersession** — *correction directe* :
Pour chaque `remplace_par: B` d'une fiche A, vérifier que B existe et porte `remplace: A`
(et inversement). Ajouter le lien réciproque manquant.

### 13. Contenu méthodologique (raisonné)
Cf. CLAUDE.md « Contenu méthodologique ». Distinguer le **raisonnement interne** (provenance
valide) du **trou factuel**, et **borner l'exception aux faits**.
```bash
grep -rln 'nature: methodologie' docs/ --include='*.md'          # pages méthodologiques
grep -rln '!!! abstract "Dérivation' docs/ --include='*.md'      # blocs Dérivation
```
- Une page `nature: methodologie` ou un bloc `!!! abstract "Dérivation"` est une
  **provenance valide** : ne pas la compter comme paragraphe non sourcé (check 10).
- **Structure** — *signalement* : un bloc `Dérivation` doit comporter ses trois temps
  (**Prémisses sourcées** avec au moins un `??? quote` · **Hypothèses** · **Dérivation**).
  Signaler ceux sans « Prémisses sourcées ».
- **Garde-fou** — *signalement* : dans une page `nature: methodologie` ou un bloc `Dérivation`,
  tout **fait/chiffre marché** posé **hors** « Prémisses sourcées » doit être sourcé. Heuristique :
  repérer les affirmations factuelles marché et les valeurs chiffrées sans `??? quote` à
  proximité ; l'exception ne couvre que méthode/math/logique.

### 11. Build MkDocs
Lancer `uv run mkdocs build --strict 2>&1` et analyser la sortie.
Relever :
- **Erreurs** (bloquantes) : liens cassés, fichiers manquants, erreurs de configuration.
- **Avertissements** : liens relatifs non résolus, ancres manquantes, fichiers non référencés dans la nav.

Utiliser `--strict` pour que les warnings soient traités comme des erreurs dans la sortie,
ce qui permet de tous les capturer. Le rapport doit lister chaque problème avec le fichier
source et le lien ou l'ancre incriminé.

## Output
Rapport structuré par catégorie. Pour chaque problème : nature, fichier, correction
appliquée (si directe) ou action recommandée (si signalement uniquement).
Écrire le rapport dans `lint-report-YYYY-MM-DD.md` à la racine (gitignored).
Commiter les corrections directes avec un message descriptif.
Logger dans `log.md` :
```
## [YYYY-MM-DD] lint | [N] problèmes — [X] corrigés directement, [Y] signalés
```
