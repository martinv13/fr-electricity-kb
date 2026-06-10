---
source_id: rte-offres-service/soutien-flexibilites-decarbonees
statut: en-vigueur
date_publication: 2026-05-29
remplace: []
remplace_par: []
validite: []
---

# Soutien aux flexibilités décarbonées (AOFD)

| Champ | Valeur |
|---|---|
| **Type** | Page web scrappée |
| **Émetteur** | RTE |
| **URL officielle** | [beneficiez-d-un-soutien-aux-effacements](https://www.services-rte.com/fr/decouvrez-nos-offres-de-services/beneficiez-d-un-soutien-aux-effacements.html) |
| **Fichier local** | `sources/rte-offres-service/md/beneficiez-d-un-soutien-aux-effacements.md` |
| **Scraping** | 2026-05-29 |

## Périmètre

Décrit l'Appel d'Offres Flexibilités Décarbonées (AOFD), dispositif de soutien public
aux effacements de consommation et au stockage d'électricité (art. L.271-4 et L.352-1-1
du code de l'énergie). Complément de rémunération en plus du mécanisme de capacité,
dont le montant dépend du prix sur ce marché.

## Points clés

### Éligibilité

- Tout site de soutirage capable de réaliser des effacements + sites de stockage.
- **Exclusions** :
  - Effacements par autoprod. conventionnelle (diesel, biocarburants).
  - Sites titulaires d'un contrat d'interruptibilité (candidature parallèle possible
    mais choix à opérer si lauréat des deux).
  - Sites ayant bénéficié d'un tarif réglementé avec option effacement (EJP/TEMPO)
    dans les 12 derniers mois (pour effacement EIF uniquement).
  - Sites de stockage raccordés avant le 2019-01-01.

### Lots (AO 2025 + S1 2026)

| Lot | Type | Seuil |
|---|---|---|
| Lot 1 | Effacement explicite — sites BT ≤ 1 MVA et HTA ≤ 1 MW | Réservé petites capacités |
| Lot 2 | Effacement explicite — sites BT > 1 MVA et HTA > 1 MW | Grandes capacités |
| Lot 3 | Effacement EIF (Indissociable de la Fourniture) | Multi-fournisseurs |
| Lot 4 | Stockage | — |

Volume maximal 2025 : **2 900 MW**.

### Engagements des lauréats

- **Lots 1, 2 et 4** (effacement explicite et stockage) : offrir la capacité contractualisée
  sur le **MA et/ou NEBCO** pendant au moins **30 jours parmi les jours signalés "EE"** par RTE.
- **Lot 3** (EIF) : activer la capacité sur les **jours signalés "EIF"** par RTE.

Jours signalés disponibles via l'API **Demand Response Signal** (Portail Data).

### Processus de candidature

- AO public sur la plateforme **BravoSolution** (rte-france.bravosolution.com).
- Les candidats retenus sont désignés par le Ministre chargé de l'énergie.
- Contrat conclu avec RTE selon les conditions générales et particulières de l'AOFD.

Calendrier AO 2025 : du **2024-08-07** au **2024-10-02**.

### Lien avec NEBCO et le mécanisme de capacité

- Les lauréats lots 1 et 2 doivent être OE (NEBCO) ou EDA (MA) pour remplir leurs engagements.
- Les lauréats lot 4 (stockage) doivent être EDA.
- Cumul possible avec le mécanisme de capacité (rémunération complémentaire).

## Articles de la KB associés

- [NEBCO](nebco.md)
- [Mécanisme d'ajustement](mecanisme-ajustement.md)
- [Agrégation — Obligations](../../agregation/obligations/index.md)

## Notes de mise à jour

| Date | Version | Changement détecté |
|---|---|---|
| 2026-05-29 | Scraping initial | AOFD 2025 clôturé ; résultats publiés |
