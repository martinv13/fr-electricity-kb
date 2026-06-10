---
source_id: rte-offres-service/valorisez-vos-flexibilites
statut: en-vigueur
date_publication: 2026-05-29
remplace: []
remplace_par: []
validite: []
---

# Valoriser vos flexibilités

| Champ | Valeur |
|---|---|
| **Type** | Page web scrappée |
| **Émetteur** | RTE |
| **URL officielle** | [valorisez-vos-flexibilites](https://www.services-rte.com/fr/decouvrez-nos-offres-de-services/valorisez-vos-flexibilites.html) |
| **Fichier local** | `sources/rte-offres-service/md/valorisez-vos-flexibilites.md` |
| **Scraping** | 2026-05-29 |

## Périmètre

Page de synthèse des voies de valorisation des flexibilités (production, consommation,
stockage) sur les mécanismes de marché opérés par RTE. Distingue la valorisation en
**capacité** (disponibilité engagée, rémunération fixe en €/MW) et en **énergie**
(activation effective, rémunération variable en €/MWh).

## Points clés

### Valorisation en capacité

| Mécanisme | Engagement | Rémunération |
|---|---|---|
| Mécanisme de capacité (AL 2017-2026) | Disponibilité PP2 via MA/NEBCO/SSYf | Prix marginal (EPEX) ou gré-à-gré |
| Mécanisme de capacité (PL 2026-2036) | Enchère RTE, engagement disponibilité hivernale | Prix issu de l'enchère |
| AO Réserves Rapide et Complémentaire | Disponibilité sur le MA | Prix marginal AO journalier/périodique |
| Réserve primaire FCR | AO journalier J-1 (automatique) | Prix marginal |
| Réserve secondaire aFRR | AO journalier J-1 (automatique) | Prix marginal |
| Interruptibilité | AO annuel, interruption < 5 sec | Prix de l'offre (capé) |

### Valorisation en énergie

| Mécanisme | Engagement | Rémunération |
|---|---|---|
| Mécanisme d'ajustement | Activation sur ordre RTE | Prix marginal (standard) ou prix de l'offre (spécifique) |
| NEBCO | Activation sur signal OE | Prix SPOT ou gré-à-gré |
| FCR (énergie) | Activation continue calée sur fréquence | Prix SPOT |
| aFRR (énergie) | Offre au pas 15 min, activation sur Ni | Prix marginal PICASSO |

### Modalités de participation

- **En direct** : contractualiser avec RTE (RE ou désigner un RE).
- **Via agrégateur** : l'agrégateur agrège plusieurs flexibilités ; l'acteur est rémunéré
  selon un contrat privé. Listes des agrégateurs disponibles sur les portails RTE.

### Interdépendances

Si une capacité est valorisée dans le mécanisme de capacité (engagement PP2),
l'acteur est **obligé d'offrir son énergie** sur un mécanisme d'équilibrage (MA ou NEBCO
pour les effacements, SSYf pour les réserves).

> Toute capacité de production respectant les limites CO2 (art. L.335-3 code énergie) a
> l'**obligation** de participer au mécanisme de capacité AL 2017-2026 (certifier ses capacités).

## Articles de la KB associés

- [NEBCO](nebco.md)
- [Services système fréquence](services-systeme-frequence.md)
- [AO Réserves Rapide et Complémentaire](ao-reserves-rapide-complementaire.md)
- [Mécanisme d'ajustement](mecanisme-ajustement.md)
- [Agrégation — Obligations](../../agregation/obligations/index.md)

## Notes de mise à jour

| Date | Version | Changement détecté |
|---|---|---|
| 2026-05-29 | Scraping initial | — |
