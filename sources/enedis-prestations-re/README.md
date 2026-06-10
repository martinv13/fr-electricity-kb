# Catalogue des prestations Enedis — Responsable d'équilibre

| Champ | Valeur |
|---|---|
| Type | reference-doc (PDF unique) |
| Émetteur | Enedis |
| URL | https://catalogue-prestations.enedis.fr/pdf/Prestations-Enedis-RE.pdf |
| Version | 2025-08-01 |
| Cadence | à chaque nouvelle version |
| Topic | agrégation |

## Description

28 fiches de prestations Enedis pour les Responsables d'Équilibre : accès plateforme
Services aux RE, flux bilans (S501–S521, S570), flux comptage (PRE01, R18/R19,
RP09/RP12/RP13), coefficients profils (S705-706, S709), bouquets (BQBA, BQBD, BQFU),
formations, Option CDC BT INF 36. Tarification fixée par délibération CRE.

Le PDF est dans `pdf/` (Git LFS). La version convertie est dans `md/`.

## Instructions de mise à jour

Vérifier si une nouvelle version est disponible (HEAD request sur l'URL ou visite du
catalogue prestations Enedis).

**Si nouvelle version :**
```bash
curl -L "https://catalogue-prestations.enedis.fr/pdf/Prestations-Enedis-RE.pdf" \
  -o sources/enedis-prestations-re/pdf/enedis-prestations-re.pdf
uv run python scripts/pdf_to_md.py \
  sources/enedis-prestations-re/pdf/enedis-prestations-re.pdf \
  sources/enedis-prestations-re/md/enedis-prestations-re.md
qmd update -c sources
```

Mettre à jour le champ « Version » dans ce fichier et la fiche `docs/sources/enedis-prestations-re.md`.
