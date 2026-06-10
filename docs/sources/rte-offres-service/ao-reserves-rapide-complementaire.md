---
source_id: rte-offres-service/ao-reserves-rapide-complementaire
statut: en-vigueur
date_publication: 2026-05-29
remplace: []
remplace_par: []
validite: []
---

# Appel d'offres Réserves Rapide et Complémentaire (AO RR-RC)

| Champ | Valeur |
|---|---|
| **Type** | Page web scrappée |
| **Émetteur** | RTE |
| **URL officielle** | [repondre-a-lappel-doffres-reserv](https://www.services-rte.com/fr/decouvrez-nos-offres-de-services/repondre-a-lappel-doffres-reserv.html) |
| **Fichier local** | `sources/rte-offres-service/md/repondre-a-lappel-doffres-reserv.md` |
| **Scraping** | 2026-05-29 |

## Périmètre

Décrit les modalités de participation aux appels d'offres pour les Réserves Rapide (RR)
et Complémentaire (RC), qui constituent la réserve tertiaire manuelle (mFRR) contractualisée
par RTE. Tout lauréat doit préalablement être acteur d'ajustement (EDA).

## Points clés

### Aléas dimensionnants (2026)

- **Hausse** : perte du groupe le plus puissant = EPR Flamanville 3 → **1 663 MW**.
- **Baisse** : perte du plus gros soutirage réseau = Grand'Maison en pompage → **1 280 MW**.

### Types de réserves

| Type | Norme | Caractéristiques |
|---|---|---|
| Réserve Rapide (RR) hausse | mFRR SPE0 (AOP) + SPE (AOJ) | DMO ≤ 13 min, DOmin ≤ 60 min, DOmax ≤ 120 min |
| Réserve Rapide (RR) baisse | mFRR SPE (AOJ, à partir pivot RT17) | DMO ≤ 13 min, DOmin ≤ 15 min, DNA ≤ 30 min |
| Réserve Complémentaire (RC) hausse | RC SPE0 (AOP + AOJ, jusqu'au pivot RT20) | DMO ≤ 30 min, DOmin ≤ 60 min, DOmax ≤ 90 min |

Volumes demandés (2026) : **500 MW RR hausse**, **250 MW RC hausse** en AOP ; complément
couvert par AOJ pour atteindre 1 163 MW total RR hausse.

### Appels d'offres périodiques (AOP) — depuis 2026

Remplace l'ancien AO annuel (règles RR-RC V5+, CRE délib. 2025-224).
Période : trimestrielle (dérogation CRE, future évolution vers mensuelle).

Calendrier 2026 :

| PL | Ouverture | Clôture | Publication |
|---|---|---|---|
| Q1 2026 | 2025-10-23 | 2025-11-22 15h | 2025-12-02 |
| Q2 2026 | 2026-01-21 | 2026-02-20 15h | 2026-03-02 |
| Q3 2026 | 2026-04-22 | 2026-05-22 15h | 2026-06-01 |

### Appels d'offres journaliers (AOJ)

- Dépôt des offres sur **RACOON** avant **J-1 10h** ; résultats à 10h30.
- Capacités retenues rémunérées au **prix marginal**.
- Offre indivisible SPE0 : puissance max 150 MW.
- Offre indivisible SPE : puissance max 20 MW, incrément max 10 MW.

### Prérequis de participation

1. **Être EDA** : avoir signé un accord de participation au MA.
2. **Avoir signé l'accord de participation RR-RC** (annexe 1 des règles RR-RC).
3. Envoyer les documents listés dans les règles RR-RC.
4. Déposer les offres via RACOON.

Si lauréat : déclarer les éléments constitutifs du périmètre de capacités agréées.

### Obligations du lauréat

- Mettre ses capacités à disposition sur le **mécanisme d'ajustement** (obligation
  contractuelle : un lauréat RR-RC doit nécessairement être EDA).
- Défaillance suivie et sanctionnée (compteur d'échecs, seuil de résiliation, cf. RM RR-RC).

### Applications SI

| Application | Rôle |
|---|---|
| **RACOON** | AO périodiques et journaliers RR-RC ; résultats |
| **CRISTAL/NER** | Notification des échanges de réserves entre EDR |

### Documentation de référence

- Règles RR-RC V5 (2025-10-01 au 2026-03-31)
- Règles RR-RC V6 (à partir du 2026-04-01)
- Accord de bloc RFP (version 2026-04-01)

## Articles de la KB associés

- [Agrégation — Processus](../../agregation/processus/index.md)
- [Source RM RR-RC](../rte-regles-marche.md#rm-rr-rc--réserves-rapide-et-complémentaire)

## Notes de mise à jour

| Date | Version | Changement détecté |
|---|---|---|
| 2026-05-29 | Scraping initial | Passage aux AOP trimestriels depuis 2026-01-01 ; RT17 notifié 2026-05-06 |
