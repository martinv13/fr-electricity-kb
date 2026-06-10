# Couverture à terme

Couvrir le besoin d'approvisionnement du portefeuille sur les **marchés à terme**, en amont
du guichet J-1. Le processus gère deux risques :

- le **risque volume** — on ne connaît pas ex ante le volume que les sites consommeront ;
- le **risque forme** — le profil horaire de la consommation et la structure horaire des prix
  ne coïncident pas avec les produits à terme standardisés.

La position résiduelle non couvrable à terme est transmise à l'[équilibrage
J-1](../equilibrage-da/index.md), dont l'enjeu — distinct — est la **précision de la prévision
court terme** pour minimiser les écarts.

Entrées :

- consommation prévisionnelle horaire par scénario ([prévision long terme](../prevision-long-terme/index.md)) ;
- scénarios de **prix horaires**, de température et d'ensoleillement ;
- **conditions économiques des contrats** (part vendue à prix fixe / en blocs vs indexée spot) ;
- position déjà couverte.

Sorties :

- ordres d'achat / vente sur les marchés à terme (EEX ou OTC) ;
- position résiduelle remise à l'[équilibrage J-1](../equilibrage-da/index.md).

---

## Déroulement

```mermaid
flowchart TD
  CONSO[(Conso horaire prév.<br/>par scénario)] --> NET
  CTR[(Structure de prix<br/>des contrats)] --> NET
  POS[(Position déjà<br/>couverte)] --> NET["1 · Position nette<br/>à couvrir"]
  NET --> DEC["2 · Décomposition<br/>base / peak"]
  SCEN[(Scénarios prix<br/>horaires / météo)] --> OPT
  DEC --> OPT["3 · Dimensionnement<br/>(scénarios défavorables)"]
  OPT --> EXE["4 · Exécution<br/>+ déclaration RTE"]
  EXE --> MARCHE["EEX / OTC"]
  OPT -.->|résidu de forme<br/>+ erreur de volume| EQ["Équilibrage J-1"]
```

### 1. Établir la position nette à couvrir

Déterminer, par échéance, le volume à couvrir = consommation prévue de la **seule part vendue
à prix fixe ou en blocs**, diminuée des volumes déjà couverts. **Exclure la part indexée au
spot** : son risque de marché est répercuté au client, donc elle n'appelle pas de couverture à
terme (voir [Offres](../../offres/index.md)). Raisonner par scénario : la dispersion du besoin
entre scénarios matérialise le **risque volume**.

### 2. Décomposer le besoin en produits à terme

Approcher le profil de consommation par une combinaison de **blocs standardisés** (base et
peak) aux échéances disponibles (calendaire, trimestre, mois). Le résidu entre le profil réel
et cette approximation par blocs constitue le **risque forme** : il n'est pas couvrable à
terme.

??? quote "Source — cre-guide-bonnes-pratiques · Marchés à terme"
    > Les contrats futurs sont des contrats à terme qui portent sur des produits standardisés
    > afin de faciliter leur échange, par exemple, la livraison de 1 MW d'électricité en base
    > (pendant toutes les heures d'une période), ou en pointe (de 8h à 20h du lundi au vendredi).
    > Les acteurs du marché de l'électricité peuvent signer des contrats de vente/d'achat
    > d'électricité pour une fourniture dans les jours, les semaines, les mois, les trimestres
    > ou les années à venir, à un prix négocié à la date de conclusion du contrat.

### 3. Dimensionner la couverture

!!! abstract "Dérivation — dimensionnement de la couverture à terme (méthodologie interne)"
    Méthode raisonnée (math + logique), sans source externe ; ses prémisses factuelles sont
    sourcées ci-dessous. L'exception ne couvre que le raisonnement, pas les faits marché.

    **Prémisses sourcées.**

    - Seule la part de volume vendue à **prix fixe ou en blocs** doit être couverte à terme : la
      part **indexée au spot** est répercutée au client, qui en porte le risque de marché.

        ??? quote "Source — cre-guide-bonnes-pratiques · Différents types de contrats"
            > Les contrats à prix fixe permettent aux acheteurs de connaître leur budget « achats
            > d'électricité » [...]. Les offres dites « à clics » [...] tout comme les offres qui
            > comportent une indexation partielle au marché journalier « spot » [...] permettent
            > [...] d'optimiser librement la stratégie de fixation de leur prix. [Contrat indexé
            > marché :] Expose le client à la volatilité du marché [...].

    - La couverture s'anticipe **bien en amont** de la livraison (prises de position
      successives), pour lisser le prix d'approvisionnement.

        ??? quote "Source — cre-guide-bonnes-pratiques · Anticipation de l'approvisionnement"
            > Cette anticipation permet également aux consommateurs de limiter le risque de se
            > retrouver « captifs » de conditions de marché défavorables au moment de la signature
            > du contrat.

    **Hypothèses.**

    - On dispose de `N` scénarios équiprobables ; chaque scénario `s` fournit une **courbe de
      consommation horaire** `c_s(t)` et une **courbe de prix horaire** `p_s(t)`.
    - **Risque volume d'ordre 1** : le volume total `Σ_t c_s(t)` est inconnu ex ante et varie
      fortement d'un scénario à l'autre (on ne sait pas combien le site consommera).
    - Les produits à terme se limitent à des blocs **base** et **peak** : la couverture `h(t)` est
      constante par bloc et ne peut épouser la forme fine de `c_s(t)`.
    - Mesure de risque = coût des scénarios les plus défavorables (≈ *Conditional Value-at-Risk*).

    **Dérivation.**

    1. **Position résiduelle valorisée au prix horaire.** Après couverture `h`, la position non
       couverte d'un scénario est `c_s(t) − h(t)`, soldée au **prix horaire** du scénario. Coût
       d'approvisionnement : `C(h, s) = Σ_t  p_s(t) · ( c_s(t) − h(t) )`.
    2. **Risque volume (ordre 1).** Régler les volumes base et peak sur la consommation **prévue**
       de la part à prix fixe/bloc ; la dispersion de `Σ_t c_s(t)` entre scénarios est le risque
       volume résiduel (sous-couvrir = exposé à la hausse des prix ; sur-couvrir = revente au spot).
    3. **Risque forme (ordre 2).** Même à volume total exact, le résidu `r_s(t) = c_s(t) − h(t)`
       reste non nul (forme fine) : le terme `Σ_t p_s(t) · r_s(t)` capte la **corrélation entre la
       forme de consommation et la forme des prix**. Minimiser `CVaR_s[ C(h, s) ]` revient à
       choisir les blocs base/peak qui réduisent ce terme ; le reste n'est pas réplicable à terme.
    4. Le **profilage** ne joue qu'au second ordre : il ne porte que sur la **répartition
       intra-journalière** de l'énergie, recalée sur la consommation **journalière effective** —
       il n'ajoute donc pas de risque volume.

        ??? quote "Source — rte-regles-marche · RM 3 — §3.R Profilage / Reconstitution des Flux"
            > Le Profilage : Une méthode nationale de Profilage permet d'estimer la Courbe de
            > Charge des Sites raccordés au RPD pour lesquels sont utilisés les Index de mesure
            > relevés avec une périodicité plus longue que le Pas de Temps utilisé pour la
            > Reconstitution des Flux. Cette méthode de Profilage est mise en œuvre par les GRD.

    5. Le **résidu de forme** `r_s(t)` et l'**erreur de prévision de volume** — non couvrables à
       terme — sont **transmis à l'équilibrage J-1**, traités au plus près du temps réel.

    Le niveau de couverture arbitre **coût attendu** (croît avec la couverture) contre **risque**
    volume + forme (décroît avec la couverture).

### 4. Exécuter et déclarer

Passer les ordres retenus en bourse (**EEX**) ou de gré à gré (**OTC**). **Déclarer à RTE tout
achat OTC** via le Service d'Échange de Blocs (Programme d'Échange de Blocs, PEB) : un volume
non déclaré n'est pas pris en compte dans le périmètre d'équilibre.

??? quote "Source — rte-regles-marche · RM 3 — §3.I.1 Service d'Échange de Blocs"
    > Les RE peuvent échanger des Blocs au travers d'accords conclus de gré à gré. Ces
    > échanges [...] sont transmis à RTE par l'intermédiaire du Service d'Echange de Blocs,
    > qui a pour objet de comptabiliser, au sein du Périmètre d'Equilibre de chaque RE
    > partie à l'échange, le transfert de volumes d'énergie ainsi réalisé. Chaque RE
    > transmet à RTE chacun des échanges qu'il a convenu avec tout autre RE.

### 5. Réviser la position en continu

À chaque actualisation de la prévision ou mouvement de marché, recalculer la position nette et
ajuster les couvertures (*rolling hedge*). Passer le relais à l'[équilibrage
J-1](../equilibrage-da/index.md) pour la position résiduelle dès l'approche du guichet J-1.

---

## Risques financiers de la couverture

Les positions à terme génèrent des **appels de marge** (collatéral) et, en OTC, un **risque de
contrepartie**. Voir
[Risques financiers](../risques-financiers/index.md#risque-de-marche-et-contrepartie).
