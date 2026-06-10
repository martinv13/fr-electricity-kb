# Règles de marché RTE

| Champ | Valeur |
|---|---|
| Type | reference-doc (collection de PDFs) |
| Émetteur | RTE |
| URL source | https://www.services-rte.com/fr/la-bibliotheque.html |
| Cadence | à chaque nouvelle version |
| Topic | agrégation |

## Description

7 chapitres PDF définissant les règles de marché RTE : programmation, mécanisme
d'ajustement, responsable d'équilibre, NEBCO, import/export, réserves rapide et
complémentaire. Versions et dates d'entrée en vigueur indépendantes par chapitre.

Les PDFs sont dans `pdf/` (Git LFS). Les versions converties en markdown sont dans `md/`
(committées, générées par `pdf_to_md_mistral.py` + `fix_rm_md.py`).

## Cartographie des fiches

**Pattern P2** (corpus à cycle unique) : les chapitres forment un même corpus « Règles de
marché RTE » → **une fiche agrégée** `docs/sources/rte-regles-marche.md`, citée au niveau
chapitre/article (ex. `Source — rte-regles-marche · RM 3 §3.I.1`) ; les obsolescences se
portent au niveau section via `validite`. *Caveat : les versions diffèrent par chapitre
(cf. table « Documents »). Si des chapitres se mettaient à évoluer de façon vraiment
indépendante, envisager une bascule en P3 (sous-dossier + fiche par chapitre).*

`md/` convertis et couverts par la fiche (7) : `rm-0-dispositions-generales`,
`rm-1-programmation`, `rm-2-mecanisme-ajustement`, `rm-3-responsable-equilibre`, `rm-5-nebco`,
`rm-6-import-export`, `rm-rr-rc`. *`rm-4-services-systeme-frequence` et
`regles-mecanisme-capacite` figurent dans la table « Documents » mais ne sont pas encore
convertis dans `md/`.*

## Documents

| Fichier | Nom | Version actuelle |
|---|---|---|
| `regles-mecanisme-capacite` | Règles mécanisme de capacité | 2023-10-05 |
| `rm-0-dispositions-generales` | RM 0 — Dispositions générales | V2 — 2026-01-01 |
| `rm-1-programmation` | RM 1 — Dispositif de programmation | V02 — 2026-01-01 |
| `rm-2-mecanisme-ajustement` | RM 2 — Mécanisme d'ajustement | V02 — 2026-01-01 |
| `rm-3-responsable-equilibre` | RM 3 — Dispositif de responsable d'équilibre | V02 — 2026-01-01 |
| `rm-4-services-systeme-frequence` | RM 4 — Services système fréquence | V02 — 2026-01-01 |
| `rm-5-nebco` | RM 5 — NEBCO | V01 — 2025-09-01 |
| `rm-6-import-export` | RM 6 — Importations et exportations | V01 — 2024-12-01 |
| `rm-rr-rc` | RM — Réserves Rapide et Complémentaire | V6 — 2026-04-01 |

## Instructions de mise à jour

### Mise à jour automatique

Script dédié qui scrape la bibliothèque RTE avec le filtre
« Règles de marché en cours de validité », compare avec les versions stockées,
et télécharge + convertit les chapitres mis à jour (annule et remplace) :

```bash
.venv/bin/python scripts/update_rte_regles_marche.py
# ou : uv run python scripts/update_rte_regles_marche.py
# aperçu sans modification : --dry-run
```

Le script :
1. Ouvre la bibliothèque RTE avec Playwright et coche le filtre via JavaScript
2. Extrait les 9 documents en vigueur (7 suivis + RM-4 ZIP ignoré + méca. capacité ignoré)
3. Compare version détectée vs version stockée dans le tableau ci-dessus
4. Télécharge et convertit (`pdf_to_md_mistral.py` + `fix_rm_md.py`) uniquement les chapitres plus récents
5. Met à jour la colonne « Version actuelle » dans ce fichier
6. Ré-indexe QMD (`qmd update -c sources`)

Prérequis : `MISTRAL_API_KEY` dans `.env` ou dans l'environnement shell.

**Après exécution :**
```bash
git diff sources/rte-regles-marche/
# Si changements → mettre à jour docs/sources/rte-regles-marche.md
git add sources/rte-regles-marche/ docs/sources/rte-regles-marche.md
git commit -m "feat(source): rte-regles-marche — mise à jour <chapitres>"
```

### Reconversion manuelle de tous les chapitres

```bash
for pdf in sources/rte-regles-marche/pdf/*.pdf; do
  name=$(basename "$pdf" .pdf)
  uv run python scripts/pdf_to_md_mistral.py "$pdf" "sources/rte-regles-marche/md/$name.md"
done
qmd update -c sources
```
