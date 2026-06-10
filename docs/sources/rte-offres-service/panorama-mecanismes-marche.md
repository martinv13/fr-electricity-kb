---
source_id: rte-offres-service/panorama-mecanismes-marche
statut: en-vigueur
date_publication: 2026-05-29
remplace: []
remplace_par: []
validite: []
---

# Panorama des mécanismes de marché gérés par RTE

| Champ | Valeur |
|---|---|
| **Type** | Page web scrappée |
| **Émetteur** | RTE |
| **URL officielle** | [panorama-des-mecanismes-de-marche-geres-par-rte](https://www.services-rte.com/fr/decouvrez-nos-offres-de-service/panorama-des-mecanismes-de-marche-geres-par-rte.html) |
| **Fichier local** | `sources/rte-offres-service/md/panorama-des-mecanismes-de-marche-geres-par-rte.md` |
| **Scraping** | 2026-05-29 |

## Périmètre

Page d'introduction aux mécanismes de marché opérés par RTE. Décrit le rôle de chaque
mécanisme et sert de point d'entrée vers les pages dédiées. Inclut également le tableau
des **dates pivot** des règles de marché (dispositions à entrée en vigueur différée).

## Mécanismes présentés

### Responsabilité d'équilibre (RE)

- Obligation de désigner un RE pour toute activité sur le marché français (production,
  consommation, import/export…).
- Le RE équilibre son périmètre jusqu'au temps réel ; les écarts constatés sont facturés
  au PRE (PMPH ou PMPB selon le sens et la tendance système).
- RTE assure l'équilibre physique du réseau en temps réel via les mécanismes d'ajustement
  et les services système fréquence.

### Services système fréquence + Réserves Rapide et Complémentaire + Mécanisme d'ajustement

- **Réserve primaire (FCR)** et **réserve secondaire (aFRR)** : contractualisées par AO
  journaliers, activation automatique.
- **Réserves tertiaires manuelles (RR, RC)** : contractualisées par AO périodiques et
  journaliers ; la RR couvre l'aléa dimensionnant (perte groupe = 1663 MW pour Flamanville 3).
- **Mécanisme d'ajustement (MA)** : offres libres soumises par les EDA, activation manuelle
  par RTE pour l'équilibre, la résolution des congestions, la reconstitution des marges.
  Offres attendues avant J-1 16h30 ; réactualisables à chaque guichet IJ.

### Dispositif de programmation

- Transmission journalière des programmes d'appel (quintuplet : puissance active + 4
  chroniques de réserve) avant J-1 16h30.
- Obligatoire pour toute installation RPT et pour les installations RPD non marginales.

### Import-Export

- 6 frontières : Grande-Bretagne, Belgique (IFB), Allemagne (IFD), Italie (IFI), Espagne
  (IFE), Suisse (IFS).
- Allocation implicite (couplage SDAC/SIDC) pour BE/DE/IT/ES ; allocation explicite (JAO)
  pour long terme et pour CH/GB.

### NEBCO

- Valorisation des modulations de consommation sur les marchés J-1 et IJ, indépendamment
  du fournisseur.
- Décalages de consommation (modulations à la hausse) possibles avec 4 méthodes de
  contrôle du réalisé.

### Mécanisme de capacité

- Ancien mécanisme AL 2017-2026 : certification + garanties de capacité (GC) + obligation
  des fournisseurs. Arrêt opérationnel fin 2025, clôture comptable 2028.
- Nouveau mécanisme PL 2026-2036 : design centralisé, enchères RTE, taxe sur contributeurs.
  Autorisé par la Commission européenne le 22 décembre 2025.

## Dates pivot des règles de marché (extrait)

Dates signalées comme notifiées ou prévisionnelles à la date du scraping (2026-05-29) :

| Code | Objet | Date |
|---|---|---|
| MA4/MA5 | Passage à 96 guichets d'offres | MA5 notifié : 2026-01-28 |
| MA11 | Participation MARI en Scheduled Activation | T1 2026 |
| MA13 | CUO au pas 15 min | T2 2026 |
| MA2/PR2 | Obligation PA pour EDA Injection RPD | T3 2026 |
| MA10 | Suppression cadre dérogatoire < 10 MW | T3 2026 |
| NF30-32/34 | Modulations à la hausse (NEBCO) | Notifiés : 2025-09-01 |
| RT17 | RR à la baisse via produit SPE | Notifié : 2026-05-06 |
| RT18/19/20 | Nouveau dimensionnement mFRR + fin RC | T4 2026 |
| SY1 | Agrégation EDR mixte (modèle cible) | S1 2026 |
| SY19 | ENR en SSYf (expérimental) | S1 2026 |
| PR4/PR5 | Passage à 96 guichets de programmation | PR5 notifié : 2026-01-28 |

## Articles de la KB associés

- [Agrégation — Processus](../../agregation/processus/index.md)
- [Agrégation — Obligations](../../agregation/obligations/index.md)

## Notes de mise à jour

| Date | Version | Changement détecté |
|---|---|---|
| 2026-05-29 | Scraping initial | Tableau des dates pivot à jour |
