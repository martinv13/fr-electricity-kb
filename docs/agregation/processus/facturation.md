# Facturation

Facturation du **service d'agrégation** aux producteurs et traitement des **factures
reçues** (règlement des écarts RTE, frais de gestion, flux financiers de marché et de
soutien), y compris les régularisations liées à la reconstitution des flux.

Périmètre : ce processus produit et reçoit les flux financiers. Il ne construit pas le prix
du service (voir [Pricing](pricing.md)) ni le suivi de marge consolidé (voir
[Pilotage & marge](pilotage-marge.md)).

Entrées :

- Paramètres contractuels du service (issus du [pricing](pricing.md) et du contrat
  d'agrégation).
- Données de mesure production (voir
  [Gestion de périmètre](gestion-perimetre.md)) et bilans de reconstitution (voir
  [Calcul des écarts](calcul-des-ecarts.md)).
- Factures de règlement des écarts et frais RTE (voir [Équilibrage J-1](equilibrage-da.md)).

Sorties :

- Factures de service émises aux producteurs.
- Reversement des recettes (marché, prime CR, activations MA, capacité) nettes du service.
- Écritures de régularisation après reconstitution définitive.

## Déroulement

1. **Calculer** la facture de service au producteur (abonnement + part variable + partage
   du taux de capture, selon le [pricing](pricing.md)).
2. **Rapprocher** les factures reçues : règlement des écarts RTE (M+1), frais de gestion
   (77 €/mois par transaction ; 7,5 €/programme de blocs), flux de marché et de soutien.
3. **Reverser** au producteur les recettes nettes (marché, prime, MA, capacité) selon le
   contrat.
4. **Régulariser** au fil de la reconstitution (M+3, M+6, M+12, M+14) : les corrections de
   bilan modifient les écarts facturés et donnent lieu à des écritures de régularisation —
   voir [Calcul des écarts](calcul-des-ecarts.md#reconstitution-des-flux--calendrier).

Les montants et frais RTE cités sont sourcés en
[Équilibrage J-1 — Facturation et frais de gestion](equilibrage-da.md#facturation-et-frais-de-gestion).
Les modalités de reversement des primes (CR), des recettes de capacité et d'ajustement
dépendent des régimes décrits en [Valorisation](../valorisation/index.md).

Voir aussi : [Pilotage & marge](pilotage-marge.md).
