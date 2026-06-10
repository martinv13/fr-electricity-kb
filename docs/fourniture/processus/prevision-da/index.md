# Prévision J-1

Produire la **consommation prévisionnelle au pas quart d'heure** pour la journée J+1, afin de
**minimiser les écarts** du périmètre d'équilibre du fournisseur-RE. Elle alimente
l'[équilibrage J-1](../equilibrage-da/index.md). La prévision d'horizon couverture relève de la
[prévision long terme](../prevision-long-terme/index.md).

Entrées :

- courbes de charge récentes ;
- profils dynamiques et facteurs d'usage agrégés ;
- prévisions de température et d'ensoleillement J-1.

Sorties :

- consommation prévisionnelle au pas quart d'heure pour J+1 → [équilibrage J-1](../equilibrage-da/index.md).

---

## Déroulement

```mermaid
flowchart TD
  CDC[(Courbes de charge<br/>récentes)] --> MOD["2 · Modèle<br/>court terme"]
  PROF[(Profils dynamiques /<br/>facteurs d'usage)] --> MOD
  METEO[/Prévisions météo J-1/] --> MOD
  MOD --> OUT[/"Conso 15 min<br/>— J+1"/]
  OUT --> EQ["Équilibrage J-1"]
```

### 1. Caler la maille sur le pas de règlement des écarts

Produire la prévision à la **maille du pas de règlement des écarts** — le **quart d'heure**
(pas de la reconstitution des flux). Pour les sites dont les index sont relevés moins finement,
la courbe de charge est estimée par **profilage** (méthode nationale mise en œuvre par les GRD).

??? quote "Source — rte-regles-marche · RM 3 — §3.R Profilage / Reconstitution des Flux"
    > Une méthode nationale de Profilage permet d'estimer la Courbe de Charge des Sites
    > raccordés au RPD pour lesquels sont utilisés les Index de mesure relevés avec une
    > périodicité plus longue que le Pas de Temps utilisé pour la Reconstitution des Flux.
    > Cette méthode de Profilage est mise en œuvre par les GRD.

### 2. Prévoir la consommation au pas quart d'heure

!!! abstract "Dérivation — prévision J-1 et minimisation des écarts (méthodologie interne)"
    Méthode raisonnée (math + logique), sans source externe ; prémisses sourcées ci-dessous.
    L'exception ne couvre que le raisonnement, pas les faits marché.

    **Prémisses sourcées.**

    - Tout écart entre soutirages réalisés et programmes est décompté et facturé par RTE au pas
      de règlement : l'imprécision de prévision se paie en coût d'écart.

        ??? quote "Source — rte-regles-marche · RM 3 — Écarts des RE"
            > Les incertitudes liées aux prévisions et les aléas de consommation, de production
            > ou de fonctionnement du réseau peuvent avoir des conséquences plus ou moins
            > importantes sur les Ecarts des RE. Pour calculer a posteriori pour chaque RE,
            > l'Ecart au Pas de Règlement des Ecarts [...], RTE décompte les énergies Injectées
            > et Soutirées sur le RPT et le RPD [...].

    **Hypothèses.**

    - La consommation J+1 par pas `Δ` (quart d'heure) est prévisible à partir des courbes
      récentes, de la météo J-1 et des profils/usages, à un bruit `ε(t)` près.

    **Dérivation.**

    1. Estimer `ĉ(t)` par pas quart d'heure (modèle court terme thermosensible + profils
       dynamiques + facteurs d'usage), pour chaque créneau de J+1.
    2. L'écart du périmètre est `Σ_t |c(t) − programme(t)|` ; le programme étant construit sur
       `ĉ(t)`, **minimiser l'erreur de prévision `c − ĉ` minimise directement le volume d'écart**,
       donc son coût de règlement.
    3. Transmettre `ĉ(t)` à l'[équilibrage J-1](../equilibrage-da/index.md), qui en déduit la
       position résiduelle à programmer.

### 3. Transmettre à l'équilibrage

Fournir la courbe `ĉ(t)` au pas quart d'heure à l'[équilibrage J-1](../equilibrage-da/index.md).
Toute incertitude résiduelle y sera arbitrée entre approvisionnement court terme et coût d'écart.
