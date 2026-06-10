# Code de l'énergie — Légifrance

| Champ | Valeur |
|---|---|
| Type | web (page dynamique JS) + PDF |
| Émetteur | Légifrance |
| URL | https://www.legifrance.gouv.fr/codes/id/LEGITEXT000023983208/ |
| Cadence | trimestrielle |
| Topic | régulation |

## Description

Code de l'énergie consolidé sur Légifrance. Deux niveaux de contenu :

- **`md/code-energie.md`** : sommaire complet (Livres, Titres, Chapitres + plages d'articles)
- **`md/extraits/`** : sections pertinentes extraites du PDF intégral (L123, L221, L316, L331-L338, R316, R331…)

Le PDF intégral (~2,5 Mo) est dans `pdf/code-energie.pdf` (Git LFS).

## Cartographie des fiches

**Pattern P3** (collection autonome) : deux documents avec des cycles de validité
indépendants → sous-dossier `docs/sources/legifrance-code-energie/` avec `index.md`
(catalogue) et une fiche par document.

| Source `md/` / `pdf/` | Rôle | Fiche |
|---|---|---|
| `md/code-energie.md` | Sommaire complet (Livres/Titres/Chapitres + plages d'articles) | `docs/sources/legifrance-code-energie/code-energie.md` |
| `md/code-energie-full.md` | Texte intégral converti | `docs/sources/legifrance-code-energie/code-energie.md` |
| `md/extraits/` | Sections pertinentes extraites (L123, L221, L316, L331-L338, R316, R331…) | `docs/sources/legifrance-code-energie/code-energie.md` |
| `md/arrete-meca-capacite-2026.md` · `pdf/joe_20260322_0070_0012.pdf` | Arrêté du 18 mars 2026 — Règles du mécanisme de capacité (205 p.) | `docs/sources/legifrance-code-energie/arrete-meca-capacite-2026.md` |

## Workflow de mise à jour

### Étape 1 — Scraper le sommaire (automatisé)

```bash
.venv/bin/python scripts/scrape_legifrance_code_energie.py
```

Charge la page via Playwright (attend la résolution du challenge Cloudflare),
extrait `#conteneurSommaire`, sauvegarde dans `md/code-energie.md`.

### Étape 2 — Télécharger le PDF (manuel)

Le endpoint de téléchargement Légifrance est protégé par un WAF qui bloque les
téléchargements programmatiques. **Télécharger manuellement** dans un navigateur :

> https://www.legifrance.gouv.fr/codes/id/LEGITEXT000023983208/
>
> → cliquer « Télécharger le code (PDF – 2,5 Mo) »

Sauvegarder sous `sources/legifrance-code-energie/pdf/code-energie.pdf`.

### Étape 3 — Convertir et extraire les sections pertinentes (automatisé)

```bash
.venv/bin/python scripts/update_legifrance_code_energie.py
```

Le script :
1. Convertit `pdf/code-energie.pdf` en markdown via `pdf_to_md.py`
2. Lit `md/code-energie.md` pour identifier les plages d'articles pertinentes
3. Extrait les sections concernées dans `md/extraits/`
4. Compare avec la version précédente et rapporte les modifications

### Étape 4 — Mettre à jour la KB

```bash
git diff sources/legifrance-code-energie/md/
```

- **Changement mineur** (date seulement) : commit direct.
- **Modification législative** : mettre à jour `docs/sources/legifrance-code-energie.md`
  et les articles KB concernés via `/update-kb`.

## Sections surveillées

| Section | Articles | Sujet |
|---|---|---|
| L123-2 à L123-4 | Effacement | Contribution aux objectifs de politique énergétique |
| L221-1 à L222-10 | CEE | Certificats d'économies d'énergie |
| L316-1 à L316-13 | Mécanisme de capacité | Cadre légal du méca. capacité |
| L331-1 à L338-3 | Fourniture élec. | Commercialisation, contrats, TRVE, agrégation |
| L337-1 à L337-12 | Tarifs réglementés | TRVE, prix |
| R316-1 à R316-42 | Méca. capacité (R) | Modalités réglementaires |
| R331-1 à D332-2 | Fourniture (R) | Modalités réglementaires |
