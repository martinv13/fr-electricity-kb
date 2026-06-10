# Guide de bonnes pratiques contractuelles — CRE

| Champ | Valeur |
|---|---|
| Type | reference-doc (PDF unique) |
| Émetteur | CRE |
| URL | https://www.cre.fr/fileadmin/Documents/Rapports_et_etudes/import/Guide-de-bonnes-pratiques.pdf |
| Version | 2023 |
| Cadence | à la prochaine publication |
| Topic | fourniture |

## Description

Guide CRE à l'intention des consommateurs professionnels (milieu et haut de portefeuille)
pour leurs achats d'électricité et de gaz. Couvre : processus de contractualisation,
types de contrats (prix fixe, à clics, indexé spot), clauses ARENH/post-ARENH,
flexibilités multisites, résiliation, marchés publics. Publié en 2023 — les sections
ARENH ont valeur historique depuis fin 2025.

Le PDF est dans `pdf/` (Git LFS). La version convertie est dans `md/`.

## Instructions de mise à jour

Document one-shot. Surveiller la publication d'une nouvelle version sur le site CRE
(section Rapports et études). Pas de vérification périodique automatisée nécessaire.

**Si nouvelle version :**
```bash
curl -L "<url>" -o sources/cre-guide-bonnes-pratiques/pdf/cre-guide-bonnes-pratiques.pdf
uv run python scripts/pdf_to_md.py \
  sources/cre-guide-bonnes-pratiques/pdf/cre-guide-bonnes-pratiques.pdf \
  sources/cre-guide-bonnes-pratiques/md/cre-guide-bonnes-pratiques.md
qmd update -c sources
```

Mettre à jour le champ « Version » dans ce fichier et la fiche `docs/sources/cre-guide-bonnes-pratiques.md`.
