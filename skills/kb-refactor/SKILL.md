# Skill : Refactoring du périmètre KB

## Objectif
Corriger le périmètre d'une section de la KB : supprimer les contenus hors-sujet,
mettre à jour toutes les descriptions et index, synchroniser le contexte QMD.

## Arguments
- `section` : nom de la section à refactorer (ex : `agregation`, `fourniture`)
- `nouveau-scope` : description du nouveau périmètre en une phrase

## Workflow

### 1. Audit du contenu existant
Lire toutes les pages de la section (`docs/<section>/`). Pour chaque page :
- Vérifier que le contenu est cohérent avec le nouveau périmètre.
- Identifier les pages ou paragraphes hors-périmètre.
- Classer : **à réécrire**, **à migrer** (contenu utile mais mal placé),
  **à supprimer** (sans valeur dans le nouveau périmètre).

Faire une recherche QMD pour détecter des termes appartenant à l'ancien périmètre :
```bash
qmd search -c kb "[termes de l'ancien périmètre]" --json
```

### 2. Proposer un plan à l'opérateur
Avant de modifier quoi que ce soit, présenter :
- Liste des pages à réécrire avec leur contenu cible
- Liste des contenus à migrer et leur destination
- Liste des pages à supprimer

Attendre la validation explicite de l'opérateur.

### 3. Appliquer les modifications
Dans l'ordre :
1. Réécrire les pages hors-périmètre (supprimer les sections erronées, rédiger le
   contenu correct à partir des sources disponibles).
2. Migrer les contenus utiles vers leur section appropriée.
3. Supprimer les pages ou sections sans utilité.

### 4. Mettre à jour toutes les descriptions
- `docs/<section>/index.md` — description générale de la section
- `docs/<section>/processus/index.md` — descriptions des sous-sections processus
- Tous les `index.md` de sous-dossiers — vérifier que les descriptions reflètent
  le nouveau périmètre
- `docs/index.md` — entrée de la section dans l'index global
- `README.md` — description du projet si la section y est mentionnée

### 5. Mettre à jour le contexte QMD
Dans `~/.config/qmd/index.yml`, corriger la description de la collection `kb` :
```yaml
collections:
  kb:
    context:
      "": "... nouveau périmètre ..."
```

### 6. Build MkDocs
```bash
uv run mkdocs build --strict 2>&1 | grep -E "WARNING|ERROR" | grep -v "git-revision"
```
Corriger tous les warnings avant de continuer.

### 7. Commiter
Utiliser un message descriptif qui explique le changement de périmètre :
```
refactor(<section>): <ancien périmètre> → <nouveau périmètre>
```

Logger dans `log.md` :
```
## [YYYY-MM-DD] update | Refactoring <section> : <ancien> → <nouveau>
```
