# ecologie-gouv — Ministère de la Transition Écologique

| Champ | Valeur |
|---|---|
| Type | Pages web statiques |
| Émetteur | Ministère de la Transition Écologique (ecologie.gouv.fr) |
| Cadence | Trimestrielle |
| Topic | fourniture |

## Description

Corpus de pages officielles du Ministère de la Transition Écologique portant sur
la réglementation énergétique française. Chaque document correspond à une thématique
distincte avec son propre cycle de publication et de mise à jour — pattern P3.

## Documents

| Fichier local | URL officielle | Description |
|---|---|---|
| `md/cee.md` | [dispositif-certificats-deconomies-denergie](https://www.ecologie.gouv.fr/politiques-publiques/dispositif-certificats-deconomies-denergie) | Dispositif CEE : obligations des fournisseurs, périodes P1-P6 |
| `md/fiscalite-energies.md` | [fiscalite-energies](https://www.ecologie.gouv.fr/politiques-publiques/fiscalite-energies) | Accise sur les énergies (CIBS), TIRUERT, cadre européen |
| `md/guide-fiscalite-energies.md` | [Guide 2026 (PDF)](https://www.ecologie.gouv.fr/sites/default/files/documents/Guide%202026%20sur%20fiscalit%C3%A9%20des%20%C3%A9nergies%202026.pdf) | Guide annuel de synthèse des tarifs d'accise (38 p.) |
| `pdf/guide-fiscalite-energies.pdf` | (même URL) | PDF original Guide 2026 (801 Ko, via Git LFS) |

## Instructions de mise à jour

Pages statiques — scraping via requests + markdownify (pas de Playwright).

**CEE :**
```bash
uv run python scripts/scrape_ecologie_cee.py
```
Écrit dans `md/cee.md`. Comparer avec la version précédente (git diff).
- Changement mineur : mettre à jour `scraped_date`.
- Changement de fond : mettre à jour `docs/sources/ecologie-gouv/cee.md`.

Points à surveiller : nouvelle période P6 (textes en cours de publication), évolutions
des bonifications « Coups de Pouce », nouveaux textes réglementaires, changements de pénalités.

**Fiscalité des énergies (page web) :**
```bash
uv run python scripts/scrape_ecologie_fiscalite_energies.py
```
Écrit dans `md/fiscalite-energies.md`. Points à surveiller : nouveaux taux d'accise,
modifications TIRUERT, nouveau lien vers le guide annuel.

**Guide annuel PDF :**

Le guide est republié chaque début d'année (généralement janvier-février) pour intégrer la
loi de finances en vigueur. Pour détecter une nouvelle version, vérifier sur la page web que
l'URL du PDF a changé (le millésime apparaît dans le nom de fichier).

```bash
# 1. Télécharger la nouvelle version (vérifier l'URL sur la page web d'abord)
curl -sL "<nouvelle-url>" -o sources/ecologie-gouv/pdf/guide-fiscalite-energies.pdf

# 2. Convertir en markdown
uv run python scripts/pdf_to_md.py \
    sources/ecologie-gouv/pdf/guide-fiscalite-energies.pdf \
    sources/ecologie-gouv/md/guide-fiscalite-energies.md

# 3. Mettre à jour la fiche
# → date_publication, notes de mise à jour, tarifs dans docs/sources/ecologie-gouv/guide-fiscalite-energies.md

# 4. Indexer
qmd update -c sources
```

## Cartographie des fiches

| Fichier local | Fiche docs/sources/ | Pattern |
|---|---|---|
| `md/cee.md` | `docs/sources/ecologie-gouv/cee.md` | P3 |
| `md/fiscalite-energies.md` | `docs/sources/ecologie-gouv/fiscalite-energies.md` | P3 |
| `md/guide-fiscalite-energies.md` | `docs/sources/ecologie-gouv/guide-fiscalite-energies.md` | P3 |
| `pdf/guide-fiscalite-energies.pdf` | (même fiche) | — |
