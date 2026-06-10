# Pricing

Construction de l'**offre de service d'agrégation** : tarification du portage de la
responsabilité d'équilibre et, le cas échéant, du service complet (programmation, trading,
optimisation du taux de capture). Le pricing fixe le **partage de valeur** entre producteur
et agrégateur.

Périmètre : ce processus construit le prix du **service** rendu au producteur. Il ne décrit
pas les **régimes de revenu** de la production (voir [Valorisation](../valorisation/index.md))
ni le suivi de marge réalisée (voir [Pilotage & marge](pilotage-marge.md)).

Entrées :

- Caractéristiques du parc et régime de soutien (issus du
  [développement commercial](developpement-commercial.md)).
- Profil de risque par filière (aléa de prévision, corrélation au système).
- Structure de coûts de l'agrégateur.

Sorties :

- Grille tarifaire du service (abonnement, part variable, partage du taux de capture).

## Structure de coûts de l'agrégateur

| Poste | Nature |
|---|---|
| Garantie bancaire RE (RTE) | Capex — montant indexé sur la taille du portefeuille |
| Coûts SI (TOPASE, GIPSE, PKI) | Capex initial + opex maintenance |
| Accès plateforme Services aux RE Enedis | Opex — 213 à 1 280 €/mois selon nombre de sites |
| Coûts d'écarts (PRE) | Variable — risque météo, aléa de production |
| Modèles de prévision production | Opex — données météo, maintenance modèles |
| Frais RTE (frais de gestion RE) | 77 €/mois par transaction import/export |

Le **coût d'écart** est le principal risque opérationnel : pour les filières à fort aléa
météo (éolien terrestre, PV), une mauvaise prévision J-1 peut générer un écart significatif,
valorisé au PMPH ou PMPB selon la tendance du système (voir
[Équilibrage J-1](equilibrage-da.md)).

Source : [Prestations Enedis RE](../../sources/enedis-prestations-re.md) ·
[RM 3 — Responsable d'équilibre](../../sources/rte-regles-marche.md).

## Modes de rémunération du service

| Service | Mode typique |
|---|---|
| Portage RE seul | Abonnement mensuel (€/MW installé ou €/site) + part variable couvrant les écarts réalisés |
| Agrégation complète | Pourcentage du chiffre d'affaires marché (ordre de 1–3 % des recettes de cession) ou abonnement fixe + variable à l'écart |
| Optimisation CR | Partage du gain de taux de capture au-dessus du M0 |

!!! warning "Source à vérifier — Niveaux de rémunération de marché"
    Ordres de grandeur des commissions d'agrégation (% du CA, partage du taux de capture)
    à étayer par une source de marché.

    ??? note "Pistes de sources"
        - **CRE — Guide des bonnes pratiques** : pratiques de pricing et de partage de
          valeur.
        - Observatoires de marché / études filière (à ingérer si pertinent).

## Profil de risque par filière

| Filière | Aléa de prévision | Corrélation avec système | Risque écart |
|---|---|---|---|
| Éolien terrestre | Élevé (vent) | Forte (corrélation parc national) | Élevé |
| Photovoltaïque | Modéré (ensoleillement J-1 fiable) | Modérée (effet duck curve) | Modéré |
| Hydraulique fil de l'eau | Modéré (débits fluviaux) | Faible | Faible à modéré |
| Biomasse / biogaz | Faible (pilotable) | Très faible | Faible |

L'aléa de production conditionne directement le coût du portage RE (risque de déséquilibre)
et donc la part variable du prix.

Voir aussi : [Complément de rémunération](../valorisation/complement-remuneration.md)
(taux de capture, levier de valeur).
