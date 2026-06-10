# Enedis Open Data — Catalogue

| Champ | Valeur |
|---|---|
| Type | web (API JSON) |
| Émetteur | Enedis |
| URL | https://opendata.enedis.fr/data-fair/api/v1/datasets?select=id,slug,title,summary,dataUpdatedAt,updatedAt,extras,bbox,topics,keywords,image,isMetaOnly,owner,-userPermissions&publicationSites=data-fair-portals:8202e53d-b000-4dba-9064-b058727b99df&truncate=250&size=250&page=1&sort=modified:-1 |
| Cadence | trimestrielle |
| Topic | fourniture |

## Description

Catalogue des jeux de données Enedis opendata (~117 datasets). API JSON retournant
les métadonnées de tous les jeux publics : consommation, production, réseau, flexibilités,
qualité. Utile pour identifier des données disponibles sur les sujets couverts par la KB.

Le catalogue JSON brut est `md/open-data-catalog.json`. Le markdown structuré est
`md/open-data-catalog.md` (généré par `scripts/enedis_catalog_to_md.py`).

## Instructions de mise à jour

```bash
curl -s "<url>" -o sources/enedis-opendata/md/open-data-catalog.json
uv run python scripts/enedis_catalog_to_md.py
qmd update -c sources
```

**Après mise à jour :** comparer le markdown avec la version précédente (git diff).
Si nouveaux jeux de données pertinents pour la KB : mettre à jour `docs/sources/enedis-opendata.md`.
