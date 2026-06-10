# Développement commercial & contractualisation

Acquisition de nouveaux clients par réponse aux **appels d'offres** (marchés publics ou
privés) ou aux **demandes de devis** (formulaire de contact, téléphone), puis élaboration
de l'offre, signature et onboarding. Voir [Pricing](../pricing/index.md) pour la
construction du prix, [Gestion de périmètre](../gestion-perimetre/index.md) pour l'entrée
des PDL et [Risques financiers](../risques-financiers/index.md) pour l'évaluation de la
solvabilité.

---

## Logigramme du cycle commercial

Le cycle va de la détection de l'opportunité jusqu'au client actif. Deux décisions
structurent le parcours : la **solvabilité** du prospect et l'**issue** de l'offre
(retenue ou non).

```mermaid
flowchart TD
  START([Opportunité commerciale]) --> TYPE{"Canal ?"}
  TYPE -- "Appel d'offres" --> AO["Analyse du cahier des charges"]
  TYPE -- "Devis : formulaire / téléphone" --> DEVIS["Qualification du besoin"]
  AO --> QUAL["Qualification : éligibilité & solvabilité"]
  DEVIS --> QUAL
  QUAL --> KYC{"Client solvable ?"}
  KYC -- non --> REFUS["Refus ou demande de garantie"]
  KYC -- oui --> DATA["Collecte données PDL & historiques de consommation"]
  DATA --> PRICE["Élaboration de l'offre — voir Pricing"]
  PRICE --> REPONSE["Remise de l'offre / réponse à l'AO"]
  REPONSE --> WIN{"Offre retenue ?"}
  WIN -- non --> LOST["Analyse de l'échec — voir Pilotage"]
  WIN -- oui --> SIGN["Signature du contrat"]
  SIGN --> ONB["Onboarding des PDL — voir Gestion de périmètre"]
  ONB --> DONE([Client actif])
```

---

## Réponse aux appels d'offres

Les marchés publics (collectivités, établissements publics) sont une voie d'acquisition
majeure pour les segments de portefeuille. La CRE recommande aux acheteurs de prévoir des
délais suffisants pour permettre aux fournisseurs de préparer leurs offres et de collecter
les données nécessaires.

**Délais indicatifs (recommandations CRE) :**

- Entre la publication du marché et la date limite de réponse : **≥ 10 jours ouvrés**.
- Entre l'attribution et le début de livraison : **≥ 3 mois** (mise à jour des systèmes GRD
  et collecte des données historiques).

??? quote "Source — cre-guide-bonnes-pratiques · Améliorer le taux de réponse des fournisseurs aux marchés publics"
    > prévoir un délai suffisant, à la fois entre la publication du marché subséquent et la
    > date limite de réponse des fournisseurs (de l'ordre de 10 jours) et entre l'attribution
    > du marché subséquent et le début de la période de livraison (de l'ordre de 3 mois),
    > pour permettre aux fournisseurs de préparer leurs offres et de collecter les données
    > nécessaires à la facturation des clients et à la réalisation des demandes de changement
    > de fournisseurs auprès des gestionnaires de réseau de distribution.

---

## Demandes de devis

Pour les segments de bas et milieu de portefeuille, traiter les demandes de devis
(formulaire de contact, téléphone) : qualifier le besoin, collecter les références des PDL,
puis proposer une offre standard ou semi-personnalisée selon le volume.

Recueillir la **forme d'offre demandée** (prix fixe, révisable, à clics, indexé spot) : elle
conditionne l'allocation du risque et donc le niveau des primes — voir
[Pricing](../pricing/index.md#allocation-du-risque-selon-la-formule-tarifaire).

---

## Qualification et solvabilité

Avant d'élaborer l'offre, évaluer la **solvabilité** du prospect. Selon le résultat, exiger une
garantie (caution, dépôt) ou refuser le prospect. Le traitement de ce risque est détaillé dans
[Risques financiers](../risques-financiers/index.md#risque-credit-client).

---

## Signature et onboarding

Une fois l'offre retenue :

1. Signature du contrat (et, pour les multi-sites, du mandat de représentation).
2. Transmission de l'offre vers la [gestion de périmètre](../gestion-perimetre/index.md)
   pour l'entrée des PDL (mise en service fournisseur via SGE).
3. Les paramètres contractuels (prix, puissance souscrite, option tarifaire) alimentent la
   [facturation](../facturation/index.md).

Les offres non retenues alimentent le [pilotage](../pilotage-marge/index.md) : l'analyse
des AO perdus fait évoluer les méthodes d'élaboration des offres.
