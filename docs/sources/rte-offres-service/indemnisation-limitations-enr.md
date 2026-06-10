---
source_id: rte-offres-service/indemnisation-limitations-enr
statut: en-vigueur
date_publication: 2026-05-29
remplace: []
remplace_par: []
validite: []
---

# Indemnisation des limitations ENR terrestres par RTE

| Champ | Valeur |
|---|---|
| **Type** | Page web scrappée |
| **Émetteur** | RTE |
| **URL officielle** | [indemnisation-des-limitations-d-enr-terrestres](https://www.services-rte.com/fr/decouvrez-nos-offres-de-services/indemnisation-des-limitations-d-enr-terrestres.html) |
| **Fichier local** | `sources/rte-offres-service/md/indemnisation-des-limitations-d-enr-terrestres.md` |
| **Scraping** | 2026-05-29 |

## Périmètre

Processus d'indemnisation des producteurs ENR terrestres HTB en cas de limitation
imposée par RTE (dimensionnement optimal du réseau ou contraintes de transit). Couvre
également les corrections de périmètre d'équilibre des Responsables d'Équilibre impactés.

## Points clés

### Contexte

RTE peut limiter l'injection des ENR terrestres en cas de contraintes de transit
réseau. Une limitation peut créer :

1. Un préjudice pour le **producteur** : Énergie Non Évacuée (ENE).
2. Un déséquilibre pour son **Responsable d'Équilibre** (RE).

### Processus en 3 étapes

#### Étape 1 — Éligibilité

- Vérification du droit à indemnisation selon le CART-P, le contrat de gestion
  prévisionnelle ou la convention de raccordement.
- Validation de la trace (période, consigne, motif) et du statut (indemnisable /
  potentiellement indemnisable / non indemnisable).
- Recueil des sites en décompte et du tarif de rachat (OA ou CR avec justificatif).

#### Étape 2 — Calcul de l'ENE et valorisation

Calcul de l'ENE = Courbe de Référence − Courbe de Mesure de la Production.

Méthodes de calcul de la Courbe de Référence :

| Filière | Durée limitation | Méthode |
|---|---|---|
| Éolien | ≤ 150 min | Méthode des Trapèzes |
| Éolien | > 150 min | K-Plus Proches Voisins Géographiques |
| PV | ≤ 60 min | Méthode des Trapèzes |
| PV | > 60 min | K-Plus Proches Voisins Géographiques |

**Correction du périmètre d'équilibre (depuis 2024-10-14)** :

- Si le délai de prévenance est insuffisant pour que le RE se rééquilibre, RTE corrige
  le périmètre RE d'une quantité égale à l'ENE.
- Le coût du déséquilibre résiduel est attribué à RTE (Compte Ajustement-Écarts).
- Contestation du RE : via le producteur ; délai de 15 jours après calcul/mise à jour ENE.

Si délai de prévenance suffisant : pas de correction de périmètre ; RTE indemnise
directement le producteur.

**Étape 3 — Facturation**
Flux financiers selon l'article 7.7 de la DTR (dépend du mécanisme de soutien OA/CR/hors soutien).

### Industrialisation du processus (depuis 2025-11-20)

- **Producteurs HTB** : service « Visualiser et traiter les limitations » (Portail Services)
  - API « Compensation for curtailment » (Portail Data).
- **Responsables d'Équilibre** : service « Visualiser les limitations HTB » + API « Big
  Energy Curtailment » (données 5 ans, au pas 15 min).

Basculement du traitement par mail vers les services en ligne :

- Limitations ≤ 31/08/2025 : traitées par mail (accessibles en consultation sur le portail).
- Limitations ≥ 01/10/2025 : traitées entièrement via le Portail Services.

### Limitations HTA (RPD)

- L'indemnisation des producteurs HTA relève des GRD (conditions dans le CARD).
- Les GRD remontent à RTE les corrections de périmètre d'équilibre induites.
- Données accessibles aux RE via l'API **Big Imbalance** (types Y23 et Y25).

### Documentation de référence

- DTR Art. 7.7 — Indemnisation des limitations ENR éolien et PV terrestre.
- DTR Art. 8.13 — Trame CART-P.
- RM 3 — Art. 3.L.5.1.3 (correction PE) et 3.Q.5 (Compte Ajustement-Écarts).

## Articles de la KB associés

- [Agrégation — Processus](../../agregation/processus/index.md)
- [Devenir responsable d'équilibre](devenir-responsable-dequilibre.md)

## Notes de mise à jour

| Date | Version | Changement détecté |
|---|---|---|
| 2026-05-29 | Scraping initial | Industrialisation en cours depuis 2025-11-20 ; correction PE RTH effective depuis 2024-10-14 |
