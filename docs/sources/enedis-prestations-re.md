---
source_id: enedis-prestations-re
statut: en-vigueur
date_publication: 2025-08-01
remplace: []
remplace_par: []
validite: []
---

# Enedis — Catalogue des prestations RE

| Champ | Valeur |
|---|---|
| **Type** | PDF référence |
| **Émetteur** | Enedis |
| **URL officielle** | [catalogue-prestations.enedis.fr — Prestations RE](https://catalogue-prestations.enedis.fr/pdf/Prestations-Enedis-RE.pdf) |
| **Fichier local** | `sources/enedis-prestations-re/pdf/enedis-prestations-re.pdf` |
| **Version / date** | En vigueur au 1er août 2025 |
| **Cadence de mise à jour** | À chaque release (délibération CRE) |
| **ID dans sources.yml** | `enedis-prestations-re` |

## Périmètre

Catalogue des **28 prestations annexes** proposées par Enedis aux **Responsables d'Équilibre (RE)**
titulaires d'un contrat GRD-RE. Il décrit pour chaque prestation : la nature de l'acte,
le mode d'accès, les délais de réalisation et la tarification (NF = non facturée, facturée,
ou sur devis). Les prix des prestations sous monopole sont fixés par délibération CRE.

Deux catégories : prestations sous monopole de distribution (réalisées exclusivement par Enedis)
et prestations en contexte concurrentiel.

## Prestations par groupe

### Accès à la plateforme Services aux RE (3 fiches)

| Fiche | Description | Tarif |
|---|---|---|
| Historique de données | Transmission d'un historique sur une période à la demande | Sur devis |
| Accès plateforme (hors Tendance) | Accès aux jeux de données périmètre Enedis ; flux de notification S+1 à M+14 | Non facturée |
| Accès plateforme (+ Tendance de calage) | Idem + tendance de calage au périmètre Enedis + jeux de données périmètre RE | Facturée — 213 à 1 280 €/mois selon taille portefeuille (≤100k / ≤1M / >1M sites) |

La plateforme Services aux RE donne accès aux courbes de charge agrégées, facteurs d'usage,
statistiques de périmètre et indicateurs de qualité. L'accès avec Tendance ajoute les données
au périmètre propre du RE (vs périmètre national Enedis).

### Bouquets de données (3 fiches)

| Fiche | Description |
|---|---|
| BQBA — Bouquet Bilans agrégés | Ensemble de flux S501/S510+ groupés en un abonnement |
| BQBD — Bouquet Bilans détaillés | Ensemble de flux S502-S503/S505/S515 groupés |
| BQFU — Bouquet Facteurs d'usage | Ensemble de flux S509/S518 groupés |

Les bouquets permettent de souscrire plusieurs flux bilans en un seul abonnement
avec facturation trimestrielle forfaitaire.

### Flux de données de comptage (6 fiches)

| Flux | Description | Périodicité |
|---|---|---|
| PRE01 | Liste des CARD-S présents au périmètre RE le mois suivant | Mensuelle (M-1) |
| R18 | Courbe de mesure de consommation (profilés et télérelevés) | Mensuelle |
| R19 | Courbe de mesure de consommation | Hebdomadaire |
| RP09 | Énergie de production des sites d'injection au périmètre RE | Mensuelle |
| RP12 | Courbe de mesure de production | Mensuelle |
| RP13 | Courbe de mesure de production | Hebdomadaire |

### Flux bilans et reconstitution des flux (9 fiches)

| Flux | Description |
|---|---|
| S501 | Bilans globaux de consommation (courbes de charge agrégées périmètre RE) |
| S502-S503 | Bilans détaillés par sous-profil |
| S505 | Bilans détaillés par sous-profil et par fournisseur/acheteur |
| S507 | Périmètre Enedis (liste des sites du RE avec profil et puissance souscrite) |
| S509 | Facteurs d'usage agrégés par sous-profil |
| S510+ | Bilans Écarts en S+1 avec tendance de calage (données avant réconciliation temporelle) |
| S511 | Bilans RecoTemp anticipés (réconciliation temporelle avant échéance officielle) |
| S515 | Bilans RecoTemp anticipés détaillés par sous-profil et par fournisseur/acheteur |
| S518 | Facteurs d'usage unitaires des sites profilés |

### Flux de données marché et système (4 fiches)

| Flux | Description |
|---|---|
| S521 | Courbes de charge des sites télérelevés agrégées par fournisseur/acheteur |
| S570 | Données ARENH (droits par fournisseur, écrêtement) |
| S705-S706 | Courbe de température nationale et régionale |
| S709 | Coefficients de profils dynamiques (J+1 et en semaine S+1) |

### Formation (2 fiches)

| Fiche | Description |
|---|---|
| E-learning reconstitution des flux | Module en ligne sur les méthodes de reconstitution des flux |
| Formation reconstitution des flux | Session présentielle |

### Option (1 fiche)

| Fiche | Description |
|---|---|
| OptionCDC BT INF 36 | Reconstitution optionnelle des flux sur la base de la courbe de consommation et/ou de production pour les sites BT ≤ 36 kVA |

## Notes techniques

- Les flux bilans sont transmis selon le calendrier défini au chapitre D du RM 3 (S+1, M+1, M+3, M+6, M+12, M+14).
- La facturation des prestations récurrentes est trimestrielle à trimestre échu.
- Les demandes RE sont adressées à la boîte e-mail dédiée aux RE chez Enedis.
- Spécificités Linky : les prestations de modification contractuelle et de mise en service
  à distance sont disponibles dès le niveau 1 (compteur communicant) ; les nouvelles
  prestations de données (courbes de charge, calendrier fournisseur) nécessitent le niveau 2.

## Articles de la KB associés

- [Agrégation — Équilibrage J-1](../agregation/processus/equilibrage-da.md) (RE — règlement des écarts)
- [Agrégation — Gestion de périmètre](../agregation/processus/gestion-perimetre.md) (déclarations, données mesure production)
- [Agrégation — Calcul des écarts](../agregation/processus/calcul-des-ecarts.md) (flux de bilan S501/S510+, reconstitution S+1→M+14)
- [Agrégation — Cadre contractuel](../agregation/obligations/cadre-contractuel.md) (contrat GRD-RE)
- [Référentiel — Entités](../referentiel/entites/index.md) (RE, Enedis)

## Notes de mise à jour

| Date | Version | Changement détecté |
|---|---|---|
| 2026-05-29 | 2025-08-01 | Ajout initial — 28 fiches en vigueur au 1er août 2025 |
