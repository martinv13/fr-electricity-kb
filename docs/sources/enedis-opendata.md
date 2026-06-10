---
source_id: enedis-opendata
statut: en-vigueur
date_publication: 2026-06-05
remplace: []
remplace_par: []
validite: []
---

# Enedis — Open Data

| Champ | Valeur |
|---|---|
| **Type** | API JSON (catalogue) + pages web |
| **Émetteur** | Enedis |
| **URL officielle** | [opendata.enedis.fr](https://opendata.enedis.fr) |
| **Fichier local** | `sources/enedis-opendata/md/open-data-catalog.md` |
| **Version / date** | Scraping du 2026-06-05 — 117 jeux de données |
| **Cadence de mise à jour** | Trimestrielle |
| **ID dans sources.yml** | `enedis-opendata` |

## Périmètre

La plateforme opendata d'Enedis publie 117 jeux de données portant sur le réseau de
distribution public d'électricité géré par Enedis en France métropolitaine.
La source est accessible via une API JSON de catalogue (`/data-fair/api/v1/datasets`)
qui retourne les métadonnées de chaque jeu : titre, résumé, mots-clés, dates de mise à jour.

Le catalogue est stocké localement sous deux formes :

- `sources/enedis-opendata/md/open-data-catalog.json` — réponse brute de l'API (référence)
- `sources/enedis-opendata/md/open-data-catalog.md` — catalogue structuré par thème, indexé QMD

## Groupes thématiques

| Thème | Nombre | Contenu représentatif |
|---|---|---|
| Consommation et soutirage | ~20 | Agrégats ½h national/régional (≤36 kVA / >36 kVA), conso annuelle par adresse, thermosensibilité par secteur d'activité et maille (commune, IRIS, EPCI, département, région), sobriété |
| Production et stockage | ~20 | Parc de production par filière (historique et dernier état), installations annuelles 2017-2025, production annuelle par maille (commune à région), agrégats ½h injection national/régional, nombre de points d'injection |
| Projets de raccordement | ~7 | Demandes en cours, nouvelles demandes, sorties — par tranche de puissance, maille régionale/départementale, historiques cumulés |
| Profils et données météo | ~6 | Coefficients des profils, coefficients de profils dynamiques J+1, gradients des profils dynamiques, température et pseudo-rayonnement, coefficients de pertes |
| Flexibilités de marché | 2 | Flexibilités déclarées et activées sur les mécanismes de marché par mois (national) et par région |
| Autoconsommation | 2 | Opérations d'autoconsommation collective actives (maille Enedis et région) |
| Mobilité électrique | ~8 | Points de charge ouverts au public — nombre, puissance, densité pour 100 000 hab., évolution par région et département, mises en service |
| Réseau de distribution | ~7 | Lignes souterraines/aériennes BT et HTA, postes HTA/BT, poteaux, données consolidées réseau |
| Qualité et bilan | ~5 | Fréquence et durée de coupure par client BT/HTA, indicateur continuité d'alimentation, bilan électrique |
| Courbes de charge fictives expérimentales | ~35 | Profils synthétiques par type (RES1, RES2, PRO1, PRO2, ENT1, ENT3) et tranche de puissance ; profils par secteur NAF (entreprises) |

## Accès aux données

Chaque jeu de données est accessible sur :
`https://opendata.enedis.fr/explore/dataset/{slug}/`

Les données sont téléchargeables en CSV, JSON, GeoJSON via l'API Data Fair.
Exemple : `https://opendata.enedis.fr/data-fair/api/v1/datasets/{id}/lines?size=10000`

## Articles de la KB associés

- [Référentiel — Entités](../referentiel/entites/index.md) (Enedis — GRD)
- [Fourniture — Processus GRD](../fourniture/processus/gestion-perimetre/index.md) (données de soutirage, profils)
- [Agrégation — Processus](../agregation/processus/index.md) (données de production)

## Notes de mise à jour

| Date | Version | Changement détecté |
|---|---|---|
| 2026-05-29 | Scraping initial | 117 jeux de données indexés via API catalogue |
| 2026-06-05 | Scraping | 4 nouveaux jeux « Nombre de points de soutirage » (>36 kVA / ≤36 kVA, maille nationale et régionale, màj 2026-05-13) ; réordonnancement de quelques entrées |
