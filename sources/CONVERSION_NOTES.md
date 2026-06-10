# Notes d'évaluation — conversions PDF→md

## Contexte

Pipeline de conversion PDF→markdown :

- **`pdf_to_md.py`** — convertisseur générique : Mistral OCR si `MISTRAL_API_KEY` disponible, sinon extraction PyMuPDF (fallback brut)
- **`pdf_to_md_mistral.py`** — Règles de Marché RTE uniquement : Mistral OCR + post-traitement `fix_rm_md.py` (normalisation titres, artefacts)

Pipeline actuel RTE : `pdf_to_md_mistral.py` + post-traitement intégré (`fix_rm_md.py`) :
1. Suppression des numéros de page résiduels
2. Espacement du SOMMAIRE
3. Niveaux de titres normalisés (comptage des points)

## Sources converties avec Mistral OCR — 2026-06-02

| Fichier | Pages | Lignes md | Notes |
|---|---|---|---|
| `rte-regles-marche/rm-0-dispositions-generales` | 138 | 2 999 | Tableau définitions continu ✓ |
| `rte-regles-marche/rm-1-programmation` | 47 | 1 531 | — |
| `rte-regles-marche/rm-2-mecanisme-ajustement` | 129 | 4 444 | Formules mathématiques à vérifier |
| `rte-regles-marche/rm-3-responsable-equilibre` | 290 | 8 903 | Plus gros chapitre |
| `rte-regles-marche/rm-5-nebco` | 126 | 3 748 | — |
| `rte-regles-marche/rm-6-import-export` | 42 | 1 286 | — |
| `rte-regles-marche/rm-rr-rc` | 68 | 2 226 | Document de référence du test initial |
| `enedis-documentation/enedis-mop-cf-043e` | 243 | 10 769 | — |
| `cre-guide-bonnes-pratiques/cre-guide-bonnes-pratiques` | 58 | 915 | — |
| `cre-deliberations/turpe7-hta-bt` | 271 | 7 045 | — |
| `cre-deliberations/meca-capacite-derogations-2026-91` | 11 | 159 | — |
| `cre-deliberations/trve-principes-directeurs-2026-69` | 11 | 275 | — |
| `cre-deliberations/trve-experimentation-2026-93` | 12 | 365 | — |

## Sources non encore converties

| Fichier | Raison | À faire |
|---|---|---|
| `enedis-prestations-re/enedis-prestations-re` | Timeout API (4.4 Mo) | Réessayer, ou découper |
| `legifrance-code-energie/code-energie` | Fichier trop grand (2.6 Mo, ~300 pages) | Vérifier limite API Mistral, ou exclure |

## Points à évaluer sur les nouvelles conversions

- [ ] Qualité du tableau des définitions dans `rm-0-dispositions-generales`
- [ ] Formules mathématiques dans `rm-2` et `rm-3` (LaTeX via Mistral OCR)
- [ ] Tableaux complexes dans `enedis-mop-cf-043e`
- [ ] Cohérence des niveaux de titres sur tous les chapitres
- [ ] Pertinence des résultats QA après ré-indexation
- [ ] `enedis-prestations-re` : tester après timeout (réessayer ou découper le PDF)

## Avantages Mistral OCR vs ancienne conversion (constatés sur rm-rr-rc)

| Problème ancienne conversion | Mistral OCR |
|---|---|
| Bullets `- -` (ex: 1137 dans rm-3) | ✓ absents |
| `<!-- image -->` dans le corps | ✓ absents |
| `<!-- formula-not-decoded -->` | ✓ absents (formules LaTeX/MathML) |
| SOMMAIRE 3–16 colonnes dupliquées | ✓ texte plat natif |
| Tableau des définitions brisé par sauts de page | ✓ continu natif |
| Niveaux de titres tous en `##` | ~ à corriger via post-traitement |
| En-têtes/pieds de page (RHE, numéros) | ~ filtrés par `extract_header/footer` + post-traitement |
