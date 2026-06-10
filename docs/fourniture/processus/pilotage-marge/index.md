---
nature: methodologie
---

# Pilotage & marge

!!! info "Méthodologie raisonnée"
    Cette page décrit une **méthode interne** (suivi, analyse, boucle d'amélioration), sans
    source externe. Les faits marché ou réglementaires mobilisés sont sourcés dans les pages
    liées ([briques de coûts](../../briques-de-couts/index.md), [pricing](../pricing/index.md)).

Piloter la **marge de fourniture** : confronter les coûts réalisés à la marge prévue au moment
de l'offre, analyser l'activité commerciale, et faire évoluer les méthodes de
[pricing](../pricing/index.md), de [couverture](../couverture/index.md) et de
[prévision](../prevision-long-terme/index.md).

Entrées :

- coûts réalisés par brique (énergie, écarts, TURPE, CEE, GO, capacité, taxes) ;
- marge prévue à l'offre ([pricing](../pricing/index.md)) ;
- résultats commerciaux (appels d'offres gagnés / perdus, taux de transformation des devis).

Sorties :

- ajustements des méthodes de pricing et de la politique commerciale.

---

## Déroulement

```mermaid
flowchart TD
  COUTS["1 · Coûts réalisés<br/>par brique"] --> ANA["2 · Analyse<br/>de la marge"]
  COMM["3 · Suivi commercial<br/>AO / devis"] --> ANA
  ANA --> METH["4 · Évolution<br/>des méthodes"]
  METH --> PRICING["Pricing / Couverture / Prévision"]
  PRICING -.-> COUTS
  PRICING -.-> COMM
```

### 1. Suivre les coûts réalisés par brique

Rapprocher, pour chaque contrat et pour le portefeuille, les coûts réalisés des
[briques de coûts](../../briques-de-couts/index.md) anticipées à l'offre : approvisionnement
effectif (couverture + coût des écarts d'[équilibrage](../equilibrage-da/index.md)), TURPE
facturé par Enedis, capacité, CEE, garanties d'origine, taxes.

### 2. Analyser l'écart de marge

Calculer la **marge réalisée = recettes − Σ coûts réalisés**, puis décomposer l'écart entre
marge prévue et marge réalisée **par brique** et **par prime de risque** (volume, forme).
Attribuer chaque écart à sa cause (erreur de prévision, coût d'écart, dérive d'une brique) pour
savoir quel paramètre corriger.

### 3. Analyser l'activité commerciale

Exploiter le **taux de transformation** des devis et l'analyse des **appels d'offres perdus**
(niveau de prix concurrent quand il est connu, segments, formes d'offre) pour situer le
positionnement prix et détecter les primes de risque trop élevées ou trop faibles.

### 4. Faire évoluer les méthodes

Réinjecter les enseignements dans les méthodes de [pricing](../pricing/index.md#primes-de-risque)
(calibrage des primes), de [couverture](../couverture/index.md) et de
[prévision](../prevision-long-terme/index.md), puis mesurer l'effet des ajustements au cycle
suivant — la boucle se referme.
