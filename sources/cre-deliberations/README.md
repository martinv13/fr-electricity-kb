# Délibérations CRE

| Champ | Valeur |
|---|---|
| Type | web (page dynamique JS) + PDFs manuels |
| Émetteur | CRE |
| URL catalogue | https://www.cre.fr/documents/deliberations |
| Cadence scraping | mensuelle |
| Topic | régulation |

## Description

Deux types de contenu :

1. **Catalogue** (`md/deliberations.md`) — liste des délibérations scrapée mensuellement,
   pour détecter les nouvelles délibérations dans le périmètre.

2. **PDFs individuels** (`pdf/` + `md/`) — délibérations pertinentes téléchargées,
   converties et indexées. Ajout automatique pour les nouvelles délibérations récentes,
   ajout manuel pour les délibérations historiques utiles.

## Cartographie des fiches

**Pattern P3** (collection de documents autonomes) : chaque délibération a sa propre
date/statut/supersession → sous-dossier `docs/sources/cre-deliberations/` avec `index.md`
(catalogue) + une fiche par délibération retenue (slug = basename du `pdf/`/`md/`). Le
catalogue brut `md/deliberations.md` sert à détecter les nouvelles délibérations.

| Fichier | Délibération | Date | Fiche docs |
|---|---|---|---|
| `pdf/turpe7-hta-bt.pdf` | TURPE 7 HTA-BT — n°2025-40 | 2025-02-04 | `docs/sources/cre-deliberations/turpe7-hta-bt.md` |
| `pdf/trve-principes-directeurs-2026-69.pdf` | Principes directeurs TRVE/OM — n°2026-69 | 2026-04-17 | `docs/sources/cre-deliberations/trve-principes-directeurs-2026-69.md` |
| `pdf/trve-experimentation-2026-93.pdf` | Expérimentation signaux tarifaires TRVE — n°2026-93 | 2026-05-07 | `docs/sources/cre-deliberations/trve-experimentation-2026-93.md` |
| `pdf/meca-capacite-derogations-2026-91.pdf` | Mécanisme de capacité dérogations PPI 2026-2027 — n°2026-91 | 2026-04-29 | `docs/sources/cre-deliberations/meca-capacite-derogations-2026-91.md` |
| `pdf/regulation-prudentielle-2025-246.pdf` | Régulation prudentielle — guichet à blanc — n°2025-246 | 2025-11-13 | `docs/sources/cre-deliberations/regulation-prudentielle-2025-246.md` |
| `pdf/regulation-prudentielle-qa-2026.pdf` | Q&R régulation prudentielle — guichet à blanc | 2026-01 | `docs/sources/cre-deliberations/regulation-prudentielle-qa-2026.md` |

## Workflow de mise à jour automatique

### Étape 1 — Scraper le catalogue

Script dédié (Playwright) qui récupère la page 1 du catalogue CRE.
La page 1 couvre ~6-8 semaines, suffisant pour une cadence mensuelle.
**Note** : Cloudflare bloque la pagination Playwright ; page 1 seule est scrapée.

```bash
.venv/bin/python scripts/scrape_cre_deliberations.py
# ou : uv run python scripts/scrape_cre_deliberations.py
```

Comparer avec la version précédente :

```bash
git diff sources/cre-deliberations/md/deliberations.md
```

### Étape 2 — Sélectionner les délibérations pertinentes

Parmi les nouvelles entrées détectées, retenir celles qui concernent :

- **Fourniture** : tarifs réglementés de vente (TRV), autorisation de fourniture,
  obligations commerciales, régulation prudentielle, CEE
- **Acheminement** : TURPE (distribution HTA-BT, transport HTB), CARD, CARE
- **Agrégation / équilibre** : responsabilité d'équilibre, mécanisme de capacité,
  NEBEF, effacement, règles de marché

Ignorer : cybersécurité, gaz, énergies renouvelables offshore (hors raccordement),
délibérations de procédure administrative interne.

### Étape 3 — Intégrer chaque délibération retenue

Pour chaque délibération sélectionnée, appliquer exactement le workflow PDF de
la skill `/add-source` :

**a) Télécharger et convertir**

```bash
# Remplacer <id> par ex. "turpe7-hta-bt", "trv-2025-01", "card-2024"
curl -sL "<url-pdf>" -o sources/cre-deliberations/pdf/<id>.pdf
uv run python scripts/pdf_to_md.py \
  sources/cre-deliberations/pdf/<id>.pdf \
  sources/cre-deliberations/md/<id>.md
qmd update -c sources
```

**b) Lire et analyser**

Utiliser `qmd get` ou `Read` pour comprendre :
- Objet de la délibération (périmètre, date, numéro)
- Sections principales et chiffres clés
- Pertinence pour les articles KB existants

**c) Créer la fiche `docs/sources/cre-deliberations/<id>.md`**

Suivre `docs/sources/_template.md` avec :
- Tableau de métadonnées (`source: sources/cre-deliberations`)
- Périmètre et résumé des sections clés
- Articles KB associés
- Notes de mise à jour (date d'ajout)

**d) Mettre à jour ce README**

Ajouter une ligne dans le tableau "Délibérations indexées" ci-dessus.

**e) Commiter**

```bash
git add sources/cre-deliberations/ docs/sources/cre-deliberations/<id>.md docs/sources/index.md
git commit -m "feat(source): cre-<id> — <description courte>"
```

Logger dans `log.md` :
```
## [YYYY-MM-DD] ingest | cre-deliberations/<id> — <description courte>
```

## Ajout manuel d'une délibération historique

Même workflow que l'étape 3 ci-dessus, sans passer par les étapes 1 et 2.
