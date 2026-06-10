# Équilibrage J-1

Approvisionner la **position résiduelle** du portefeuille — celle qui reste après la
[couverture à terme](../couverture/index.md) — sur les marchés **J-1** et **infra-journalier**,
en **minimisant le coût d'équilibrage** = coût d'approvisionnement court terme + coût des écarts.
L'enjeu amont, la précision de la prévision, relève de la [prévision J-1](../prevision-da/index.md).

Entrées :

- consommation prévisionnelle J-1 au pas quart d'heure ([prévision J-1](../prevision-da/index.md)) ;
- position déjà couverte à terme ;
- prix des marchés J-1 et infra-journalier.

Sorties :

- courbes d'offres pour l'enchère J-1, ordres infra-journaliers ;
- position programmée auprès de RTE (puis facture d'écarts a posteriori).

---

## Déroulement

### 1. Calculer la position résiduelle

Calculer, par créneau quart d'heure, la position résiduelle = **consommation prévue J-1 −
volumes déjà couverts à terme**. C'est cette position, et non la consommation totale, qui est
approvisionnée à court terme.

### 2. Construire les courbes d'offres pour le marché J-1

Soumettre les courbes d'offres d'achat (volume, prix par créneau) au **marché journalier**,
apparié par enchères implicites couplées à l'échelle européenne.

??? quote "Source — rte-regles-marche · RM 0 — Glossaire (Couplage de Marché)"
    > **Couplage de Marché Journalier** : Le mécanisme de marché où les ordres d'achat et de
    > vente du marché d'électricité journalier sont appariés de manière simultanée avec
    > l'allocation des Capacités à l'horizon journalier (J-1) via des enchères implicites
    > [...].

### 3. Ajuster en infra-journalier

Ajuster la position au fil de l'eau sur le **marché infra-journalier** (appariement continu
jusqu'à proximité du temps réel), à mesure que la prévision se précise.

### 4. Dimensionner l'arbitrage marché / écarts

!!! abstract "Dérivation — arbitrage approvisionnement court terme / écarts (méthodologie interne)"
    Méthode raisonnée (math + logique), sans source externe ; prémisses sourcées ci-dessous.
    L'exception ne couvre que le raisonnement, pas les faits marché.

    **Prémisses sourcées.**

    - Tout écart entre soutirages réalisés et volumes programmés est décompté et facturé par RTE
      au pas de règlement.

        ??? quote "Source — rte-regles-marche · RM 3 — Écarts des RE"
            > Les incertitudes liées aux prévisions et les aléas de consommation, de production
            > ou de fonctionnement du réseau peuvent avoir des conséquences plus ou moins
            > importantes sur les Ecarts des RE. Pour calculer a posteriori pour chaque RE,
            > l'Ecart au Pas de Règlement des Ecarts entre les Injections et les Soutirages dans
            > son Périmètre, RTE décompte les énergies Injectées et Soutirées [...].

    **Hypothèses.**

    - La position résiduelle `r(t)` est incertaine (erreur de prévision), de loi connue.
    - Coût = volume programmé acheté au prix de marché + écart résiduel valorisé au **prix de
      règlement des écarts** (PRE).

    **Dérivation.**

    1. Programmer un volume `q(t)` sur le marché J-1/infra ; l'écart résiduel est `r(t) − q(t)`.
    2. Coût attendu : `Σ_t [ p_marché(t) · q(t) + E( PRE · ( r(t) − q(t) ) ) ]`.
    3. Minimiser conduit à programmer `q(t)` au plus près de l'**espérance de `r(t)`** ; le coût
       d'écart résiduel **décroît avec la précision de la [prévision J-1](../prevision-da/index.md)**
       et avec l'usage de l'infra-journalier proche du temps réel.

### 5. Subir le règlement des écarts

RTE calcule a posteriori le volume et le prix de l'écart au pas de règlement. Rapprocher ce coût
réalisé du [pilotage & marge](../pilotage-marge/index.md).

---

## Échanges détaillés (J-1 → règlement)

```sequence
actors:
  - id: F
    label: Fournisseur-RE
  - id: B
    label: Bourse (EPEX)
  - id: R
    label: RTE
  - id: G
    label: Enedis

phases:
  - id: P1
    label: Marché journalier J-1
    note: enchères implicites couplées
    messages:
      - from: F
        to: F
        label: Calcul position résiduelle
        data: [prévisions J-1, volumes couverts à terme]
        style: self
      - from: F
        to: B
        label: Courbes d'offres d'achat
        data: ["volume MWh, prix €/MWh", par créneau horaire]
      - from: B
        to: F
        label: Résultat d'appariement (market coupling)
        data: ["volumes alloués, prix spot €/MWh"]
        style: return
      - from: B
        to: R
        label: Programmes prévisionnels par RE
        data: [volumes alloués par fournisseur-RE]
        style: return

  - id: P2
    label: Marché infra-journalier
    note: appariement continu jusqu'au temps réel
    messages:
      - from: F
        to: B
        label: Ordres d'ajustement de position
        data: [volumes résiduels à couvrir]
      - from: B
        to: F
        label: Confirmation de transaction
        style: return

  - id: P3
    label: Règlement des écarts
    note: post temps réel
    messages:
      - from: G
        to: R
        label: Données de soutirage réel
        data: [courbes de charge agrégées par RE]
      - from: R
        to: R
        label: Calcul des écarts de périmètre
        data: [soutirages réels vs. programmes J-1]
        style: self
      - from: R
        to: F
        label: Facture des écarts d'équilibrage
        data: ["prix règlement des écarts (€/MWh)"]
        style: financial
      - from: F
        to: R
        label: Paiement des écarts
        style: financial
```
