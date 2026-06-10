# TURPE — Coût d'acheminement

## Principes

Le TURPE (Tarif d'Utilisation des Réseaux Publics d'Électricité) est fixé par la CRE et
s'applique identiquement à tous les fournisseurs pour un même client. Il rémunère le
service d'acheminement de l'électricité depuis les réseaux publics jusqu'au point de
livraison du client. Le fournisseur le collecte auprès du client et le reverse au
gestionnaire de réseau.

## Formule de calcul

Le TURPE se compose de plusieurs termes tarifaires dont le total dépend de la puissance
souscrite, de l'énergie consommée et des caractéristiques du site.

**Composantes principales (TURPE 7 HTA-BT, en vigueur depuis le 1er août 2025) :**

| Composante | Abréviation | Nature |
|---|---|---|
| Composante annuelle de gestion | CG | Forfaitaire par point de livraison |
| Composante annuelle de comptage | CC | Forfaitaire selon type de compteur |
| Composante annuelle de soutirage | CS | Puissance souscrite + énergie par poste horosaisonnier |
| Composante de dépassement de puissance souscrite | CMDPS | Dépassements constatés |
| Composante de l'énergie réactive | CER | Énergie réactive excédentaire |

Un **terme tarifaire spécifique** s'applique depuis le 1er août 2025 aux clients sans
compteur évolué (hors impossibilité technique) : **6,48 € facturés tous les deux mois**,
majoré de **4,14 €/2 mois** pour ceux qui ne communiquent pas leurs index.

??? quote "Source — cre-deliberations · TURPE 7 HTA-BT (Délibération n°2025-40) — Structure des termes tarifaires"
    > A compter du 1er août 2025, les consommateurs non équipés d'un compteur évolué, à
    > l'exception des cas d'impossibilité technique [...], seront redevables d'un terme
    > tarifaire spécifique [...]. Son montant est fixé à 6,48 € facturés tous les deux mois
    > à partir du 1er août 2025 [...]. les clients sans compteur évolué qui ne font pas la
    > démarche de communiquer à Enedis leurs index [...] une majoration [...] à hauteur de
    > 4,14 € facturés tous les deux mois.

## À qui le montant est payé

Au gestionnaire de réseau de distribution (GRD) : principalement **Enedis** pour les clients
HTA et BT, ou le gestionnaire de réseau de distribution local (Strasbourg, SIGEIF…) selon
la zone géographique. Pour les clients directement raccordés au réseau de transport :
à **RTE**.

??? warning "Source à vérifier — Circuit de paiement fournisseur → GRD/RTE"
    Pistes :

    - **Code de l'énergie, art. L.341-2 et L.342-1** — définissent le TURPE et la relation
      contractuelle entre le fournisseur, le gestionnaire de réseau et le client pour
      l'acheminement.
    - **CRE — Délibération n°2025-40 portant TURPE 7 HTA-BT** — décrit les modalités de
      facturation entre le GRD et les utilisateurs du réseau (dont les fournisseurs).

## Données d'entrée nécessaires au calcul

- Type d'alimentation (HTA, BT ≥ 36 kVA, BT < 36 kVA) et option tarifaire souscrite
- Puissance souscrite (kVA ou kW)
- Énergie soutirée par poste horosaisonnier (si comptage multi-postes HP/HC, pointes…)
- Dépassements de puissance souscrite constatés par le compteur (pour la CMDPS)
- Énergie réactive inductive excédentaire (pour les sites éligibles à la CER)
- Présence ou absence d'un compteur évolué (Linky ou équivalent)

## Temporalité du calcul

- Les **tarifs unitaires** (€/kVA/an, €/MWh, €/kVAr…) sont publics, fixés par délibération
  CRE, et connus à l'avance pour toute la période tarifaire.
- Les **montants exacts** par client ne sont connus qu'après la période de consommation
  pour les composantes variables (CS énergie, CMDPS, CER) car ils dépendent de données
  relevées.
- Pour le **pricing**, les éléments fixes (CG, CC, CS puissance sur la base de la puissance
  souscrite connue) sont déterminés immédiatement ; les composantes variables sont estimées
  à partir du profil de consommation du client.

## Temporalité de la facturation et besoin de trésorerie

Le fournisseur facture le TURPE au client avec la même périodicité que l'énergie (mensuelle
ou bimestrielle). Le GRD adresse au fournisseur une facture de TURPE distincte, qui
constitue une charge directe du fournisseur à reverser. Pour les clients sans télérelève,
la facturation intermédiaire repose sur des index estimés, avec régularisation à la relève.

## Traitement contractuel / répercussion client

- **Pass-through à l'euro** : le TURPE facturé par le GRD est répercuté intégralement au
  client. Toute évolution tarifaire CRE (révision annuelle, changement de version TURPE)
  est automatiquement répercutée sans impact sur la marge du fournisseur.
- **Inclus dans un prix global** : le fournisseur absorbe les variations du TURPE dans sa
  marge ; il supporte le risque de hausse tarifaire CRE en cours de contrat.

## Mécanisme de régularisation

Pour les clients sans télérelève : facturation intermédiaire sur index estimés,
régularisation à chaque relève réelle (en général annuelle pour les petits sites). Pour
les clients équipés de Linky (télérelève quotidienne), la facturation est directement basée
sur la consommation réelle ; les ajustements sont mineurs et fréquents.

## Risques fournisseur

- Faible en pass-through : le risque tarifaire est intégralement transféré au client.
- En cas d'inclusion dans un prix global fixe : risque de hausse TURPE en cours de contrat
  (révisions annuelles de la CRE, ou entrée en vigueur d'une nouvelle version TURPE en
  milieu de contrat).
- Risque de dépassements de puissance souscrite imprévus (CMDPS) si le client modifie ses
  usages sans mettre à jour sa puissance souscrite.

## Références légales / réglementaires

- CRE — Délibération n°2025-40 portant TURPE 7 HTA-BT (en vigueur depuis le 1er août 2025)
- [Obligations — TURPE](../obligations/index.md#turpe-tarif-dutilisation-des-reseaux) pour
  le détail des composantes et la trajectoire d'évolution
