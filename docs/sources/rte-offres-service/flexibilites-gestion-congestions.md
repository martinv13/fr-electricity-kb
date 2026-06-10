---
source_id: rte-offres-service/flexibilites-gestion-congestions
statut: en-vigueur
date_publication: 2026-05-29
remplace: []
remplace_par: []
validite: []
---

# Flexibilités pour la gestion des congestions réseau

| Champ | Valeur |
|---|---|
| **Type** | Page web scrappée |
| **Émetteur** | RTE |
| **URL officielle** | [flexibilites-valorisez-vos-services-pour-la-gestion-des-congestions-reseau](https://www.services-rte.com/fr/decouvrez-nos-offres-de-services/flexibilites-valorisez-vos-services-pour-la-gestion-des-congestions-reseau.html) |
| **Fichier local** | `sources/rte-offres-service/md/flexibilites-valorisez-vos-services-pour-la-gestion-des-congestions-reseau.md` |
| **Scraping** | 2026-05-29 |

## Périmètre

Démarche expérimentale de RTE pour intégrer stockage et effacement dans le dimensionnement
du réseau de transport, en substitution ou en complément aux investissements réseau
(art. 3.Q.5 RM 3). AO locaux pluriannuels pour les zones identifiées en contrainte.

## Points clés

### Contexte

RTE intègre déjà la possibilité d'écrêter ponctuellement la production ENR pour éviter
des investissements réseau disproportionnés (principe du **dimensionnement optimal**).
La démarche "flexibilités congestions" étend ce principe au stockage et à l'effacement.

Si une flexibilité est économiquement pertinente vs. l'investissement réseau, RTE
contractualise un service de flexibilité via un AO local.

### Structure des appels d'offres

Les AO flexibilités rémunèrent :

- Une **rémunération fixe** pour la disponibilité de la capacité (€/MWh réservé sur période d'engagement).
- Une **rémunération variable** à l'activation (€/MWh activé).

L'acteur s'engage sur :

- La disponibilité d'une capacité (injection ou soutirage selon la nature de la contrainte).
- L'activation sur ordre de RTE.

Caractéristiques définies au cas par cas selon la zone (puissance, durée, délai d'activation…).

### État d'avancement (à la date du scraping)

| Zone | Statut |
|---|---|
| Perquie (Lot B) | AO soumis le 2022-06-29 aux entreprises aptes ; en cours |
| Sétier (Lot A) | Suspendu en mars 2022 (non pertinent économiquement) |
| Henri Paul, Aubusson | Retirés du périmètre d'expérimentation |

Nouvelles zones potentielles à identifier au fil de la concertation CURTE (GT Stockage).

### Éligibilité

- **Stockage** et **effacement** uniquement.
- Localisation permettant une influence significative sur les ouvrages RPT identifiés en contrainte.
- Avis de marché publié au JOUE (n°2021/S 248-658014) ; candidats sélectionnés après
  déclaration d'aptitude.

### Données de référence disponibles (zone Perquie)

- Chroniques de puissance de dépassement 2025 (86 MW ENR) et 2030 (147 MW ENR).
- Chroniques de marges à la réinjection (raccordements sur postes Perquie et Barbotan).

### Lien avec RM 3 et S3REnR

- Cadre contractuel basé sur l'article 3.Q.5 du Chapitre 3 des Règles de Marché (Compte
  Ajustement-Écarts — flexibilités réseau).
- Coordination avec la publication des contraintes résiduelles de transit dans les S3REnR.

## Articles de la KB associés

- [Valoriser vos flexibilités](valorisez-vos-flexibilites.md)
- [Source RM 3](../rte-regles-marche.md#rm-3--dispositif-de-responsable-déquilibre)
- [Agrégation — Obligations](../../agregation/obligations/index.md)

## Notes de mise à jour

| Date | Version | Changement détecté |
|---|---|---|
| 2026-05-29 | Scraping initial | Page relativement ancienne (2021-2022) — vérifier si nouvelles zones identifiées |
