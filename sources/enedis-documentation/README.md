# Enedis — Documentation technique

| Champ | Valeur |
|---|---|
| Type | reference-doc (PDFs) |
| Émetteur | Enedis — Direction Clients et Territoires |
| URL | — |
| Cadence | Manuelle |
| Topic | fourniture, agrégation |

## Documents

| Fichier | Référence | Version | Date |
|---|---|---|---|
| `enedis-mop-cf-043e.md` | Enedis-MOP-CF_043E | V1 | 15/09/2025 |
| `enedis-mop-cf-040e.md` | Enedis-MOP-CF_040E | V1 | 15/09/2025 |

## Description

Documentation technique Enedis à destination des acteurs de marché.

### Enedis-MOP-CF_043E — Modèle de contrat GRD-F (Contrat Unique)

Modèle de contrat Enedis / Fournisseur relatif à l'accès au Réseau Public de
Distribution (RPD), à son utilisation et à l'échange de données pour les Points de
Connexion en Contrat Unique. Remplace Enedis-FOR-CF_02E à l'identique dans le cadre
du projet de simplification documentaire Enedis (ref. Enedis-MOP-RCA_003E).

## Cartographie des fiches

**Pattern P2** : 2 documents techniques Enedis regroupés en **une fiche agrégée**
`docs/sources/enedis-documentation.md`.

| Source `md/` | Fiche |
|---|---|
| `enedis-mop-cf-043e.md` | `docs/sources/enedis-documentation.md` |
| `enedis-mop-cf-040e.md` | `docs/sources/enedis-documentation.md` |

## Instructions de mise à jour

Mise à jour manuelle uniquement. Pour chaque nouveau PDF :

```bash
cp <fichier.pdf> sources/enedis-documentation/pdf/<nom>.pdf
python scripts/pdf_to_md.py \
  sources/enedis-documentation/pdf/<nom>.pdf \
  sources/enedis-documentation/md/<nom>.md
qmd update -c sources
```

Mettre à jour le tableau Documents ci-dessus et la fiche `docs/sources/enedis-documentation.md`.
