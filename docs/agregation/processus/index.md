# Processus — Agrégation

Processus opérationnels de l'agrégateur de production renouvelable, du développement
commercial jusqu'au pilotage de la marge. Couvre uniquement l'agrégation de production
ENR (éolien, PV, hydro fil de l'eau, biomasse) — hors effacement et flexibilité de
consommation.

Chaque processus est rédigé comme un guide opérationnel (périmètre, entrées, sorties,
déroulement). Les **obligations** réglementaires sous-jacentes sont dans
[Obligations](../obligations/index.md) ; les **régimes de revenu** dans
[Valorisation](../valorisation/index.md).

## Chaîne de valeur opérationnelle

```mermaid
flowchart LR
  DC[Développement commercial] --> PR[Pricing]
  PR --> GP[Gestion de périmètre]
  GP --> PCT[Prévisions court terme]
  PCT --> EDA[Équilibrage J-1]
  EDA --> EIJ[Équilibrage infrajournalier]
  PCT --> MA[Dépôt offres MA]
  MA --> ACT[Activations MA]
  EIJ --> FAC[Facturation]
  ACT --> FAC
  FAC --> PM[Pilotage & marge]
  PM -.retour.-> PR
```

## Acquisition et cadrage

- [**Développement commercial**](developpement-commercial.md) : prospection,
  contractualisation et onboarding des producteurs
- [**Pricing**](pricing.md) : construction de l'offre de service (abonnement, part
  variable, partage du taux de capture)
- [**Gestion de périmètre**](gestion-perimetre.md) : entrées/sorties de sites,
  déclarations RTE/GRD, flux de données Enedis

## Exploitation court terme

- [**Prévisions court terme**](previsions-court-terme.md) : prévision de production par
  filière (modèles météo, courbes de puissance)
- [**Équilibrage J-1**](equilibrage-da.md) : transmission des programmes et vente
  day-ahead, minimisation de l'écart attendu
- [**Équilibrage infrajournalier**](equilibrage-ij.md) : réajustement des programmes et
  positions au fil des guichets intrajournaliers
- [**Pilotage des arrêts prix négatifs**](pilotage-arrets-prix-negatifs.md) : détection
  et exécution des arrêts obligatoires

## Mécanisme d'ajustement

- [**Dépôt des offres MA**](depot-offres-ma.md) : soumission des offres d'ajustement
- [**Activations sur le MA**](activations-ma.md) : traitement des ordres d'activation RTE

## Aval

- [**Facturation**](facturation.md) : facturation des producteurs et règlement des
  écarts RTE
- [**Pilotage & marge**](pilotage-marge.md) : suivi du compte de résultat et du risque
