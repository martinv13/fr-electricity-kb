---
source_id: rte-offres-service/nebco
statut: en-vigueur
date_publication: 2026-05-29
remplace: []
remplace_par: []
validite: []
---

# NEBCO — Notification d'Échanges de Blocs de Consommation

| Champ | Valeur |
|---|---|
| **Type** | Page web scrappée |
| **Émetteur** | RTE |
| **URL officielle** | [Valoriser-des-modulations-de-consommation-sur-le-marché-avec-le-mécanisme-nebco](https://www.services-rte.com/fr/decouvrez-nos-offres-de-services/Valoriser-des-modulations-de-consommation-sur-le-marché-avec-le-mécanisme-nebco.html) |
| **Fichier local** | `sources/rte-offres-service/md/Valoriser-des-modulations-de-consommation-sur-le-marché-avec-le-mécanisme-nebco.md` |
| **Scraping** | 2026-05-29 |

## Périmètre

Décrit le mécanisme NEBCO permettant à tout site de soutirage raccordé en France
métropolitaine de valoriser ses effacements (modulations à la baisse) et, pour certaines
méthodes, les décalages de consommation (modulations à la hausse), sur les marchés
de l'énergie (J-1 et IJ), **sans accord du fournisseur**.

## Points clés

### Principe

L'Opérateur d'Effacement (OE) agrège des sites, vend l'effacement (ou achète l'énergie
en cas de modulation à la hausse) sur le marché, et déclare ses programmes de modulation
à RTE. RTE verse ensuite une compensation aux fournisseurs des sites concernés.

- Déclaration des programmes : **à partir de 9h J-1** jusqu'à **J-1h avant le début de l'effacement**.
- Capacité minimale par site : **100 kW**.
- Participation directe (OE soi-même) ou indirecte (via un OE tiers).

### Modulations à la hausse (décalages de consommation)

Disponibles depuis la date pivot NF30 (notifié : **2025-09-01**). Soumises à deux
indicateurs de cohérence calculés mensuellement :

- **Bilan énergétique** : volumes à la hausse ≤ volumes à la baisse.
- **Ratio énergétique** : suivi de la proportion hausse/baisse.

Restriction : non autorisées pendant les plages PP1 du mécanisme de capacité en vigueur
au 2025-09-01 (jusqu'au pivot NF35).

### Méthodes de contrôle du réalisé

| Méthode | Effacement | Modulation à la hausse |
|---|---|---|
| Rectangle à double référence corrigée | ✓ | À partir de NF33 |
| Prévision de consommation | ✓ | ✓ (depuis NF32 notifié 2025-09-01) |
| Historique de consommation | ✓ | ✓ (depuis NF31 notifié 2025-09-01) |
| Rectangle algébrique site à site | ✓ | — |
| Méthode des panels | ✓ | ✓ (depuis NF34 notifié 2025-09-01) |

Les méthodes "prévision" et "historique" nécessitent une **homologation préalable** du site.

### Processus de qualification OE

1. Signer un **accord de participation** aux règles NEBCO.
2. Obtenir un **agrément technique** (dossier + tests de pilotage certifiant la capacité
   à moduler les sites).
3. Disposer d'un périmètre d'équilibre (en propre ou via un RE tiers).
4. Accéder au SI de RTE (certificat PKI + API NEBEF).

Cas particulier **sites profilés** (sans télérelevé fin) : qualification délivrée par RTE,
audits par Organisme de Contrôle mandaté par RTE, à la charge de l'OE.

### Versement fournisseur

Mécanisme de compensation calculé selon les formules de la RM 0 FT1 :

- **Modèle régulé** : montants publiés par RTE (barèmes versement NEBEF).
- **Modèle contractuel** : conditions fixées entre OE et fournisseur.

### Applications SI

| Application | Rôle |
|---|---|
| **API NEBEF v1** | Transmission et consultation des données d'effacement |
| **RMC** (volet NEBCO) | Périmètres EDE, FIPS, données GRD, listes d'engagement AOFD |

### Documentation de référence

- RM 0 — FT1 (versement fournisseur), FT2 (courbe de référence EDA)
- RM 5 — NEBCO (V01 — 2025-09-01)
- Règles SI NEBEF 3.6 (2025-04-01)

## Articles de la KB associés

- [Agrégation — Obligations](../../agregation/obligations/index.md)
- [Soutien flexibilités décarbonées](soutien-flexibilites-decarbonees.md)
- [Source RM 5](../rte-regles-marche.md#rm-5--nebco)

## Notes de mise à jour

| Date | Version | Changement détecté |
|---|---|---|
| 2026-05-29 | Scraping initial | RM 5 V01 en vigueur depuis 2025-09-01 ; modulations à la hausse activées |
