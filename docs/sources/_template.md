---
# Front-matter de validité (machine-lisible, lu par /lint-kb)
source_id: identifiant                 # chemin de la fiche sous docs/sources/, sans .md
statut: a-verifier                     # en-vigueur | partiellement-obsolete | obsolete | projet | a-verifier
date_publication:                      # YYYY ou YYYY-MM-DD (date de publication du document)
remplace: []                           # source_id(s) que CE document remplace
remplace_par: []                       # source_id(s) qui remplacent CE document (tout ou partie)
validite: []                           # obsolescences partielles, au niveau section :
# validite:
#   - section: "Libellé exact tel que cité dans docs/ après le « · »"
#     statut: obsolete
#     remplace_par: autre/source_id
#     note: "Pourquoi cette section n'est plus applicable / par quoi elle est remplacée"
---

# [Nom de la source]

| Champ | Valeur |
|---|---|
| **Type** | PDF référence / Page web scrappée |
| **Émetteur** | RTE / CRE / Légifrance / ... |
| **URL officielle** | — |
| **Fichier local** | `sources/{id}/pdf/nom.pdf` ou `sources/{id}/md/...` |
| **Version / date** | — |
| **Cadence de mise à jour** | Mensuelle / Trimestrielle / À chaque release |
| **ID dans sources.yml** | `identifiant` |

## Périmètre

<!-- Ce que couvre ce document, en 3-5 phrases. -->

## Sections clés

<!-- Pour chaque section importante :
     titre → référence (article, page) → ce qu'on y trouve -->

- **§X.X [Titre]** (p. XX) : description
- **Annexe X** (p. XX) : description

## Articles de la KB associés

<!-- Liens vers les pages docs/ qui s'appuient sur cette source. -->

- [Section concernée](../agregation/index.md)

## Notes de mise à jour

| Date | Version | Changement détecté |
|---|---|---|
| — | — | — |
