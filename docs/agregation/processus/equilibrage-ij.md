# Équilibrage infrajournalier

Réajustement des programmes d'injection et des positions de marché en cours de journée, au
fil des guichets intrajournaliers, pour suivre l'actualisation des prévisions de production
et réduire l'écart résiduel au plus près du temps réel.

Périmètre : ce processus prend la suite de l'[équilibrage J-1](equilibrage-da.md) après le
guichet day-ahead. Il ne couvre pas le dépôt d'offres d'ajustement (voir
[Dépôt des offres MA](depot-offres-ma.md)).

Entrées :

- Prévisions de production actualisées en cours de journée (voir
  [Prévisions court terme](previsions-court-terme.md)).
- Position de marché issue de l'[équilibrage J-1](equilibrage-da.md).
- Prix intraday.

Sorties :

- Programmes actualisés transmis à RTE (TOPASE) à chaque guichet.
- Positions intraday ajustées (achat/vente du résiduel).

## Déroulement

1. **Réactualiser** la prévision de production à chaque guichet (96 guichets au pas 15 min
   depuis le 28 janvier 2026 — voir [Programmation](../obligations/programmation.md)).
2. **Recaler** le programme d'appel dans TOPASE pour refléter la nouvelle prévision.
3. **Ajuster** la position de marché sur l'infrajournalier : vendre le surplus ou racheter
   le déficit prévisionnel pour réduire l'écart attendu.
4. **Comparer** le coût d'un ajustement intraday au coût d'écart attendu (PRE) : n'ajuster
   que si l'ajustement est moins cher que l'écart qu'il évite.

!!! abstract "Dérivation — Arbitrage ajustement intraday vs coût d'écart (méthodologie interne)"
    Méthode raisonnée (math + logique), sans source externe ; prémisses sourcées ci-dessous.

    **Prémisses sourcées.** L'écart résiduel est valorisé au PRE (PMPH/PMPB selon la
    tendance système) ; les guichets intraday permettent de recaler le programme jusqu'à
    J 22h.
    ??? quote "Source — rte-regles-marche · RM 3 (règlement des écarts) / RM 1 (guichets)"
        > Voir [Équilibrage J-1 — Règlement des écarts](equilibrage-da.md#règlement-des-écarts-re)
        > et [Programmation](../obligations/programmation.md) pour les citations RM.

    **Hypothèses.** Coût d'ajustement intraday connu (prix intraday + frais) ; espérance de
    coût d'écart estimable à partir de la distribution d'erreur de prévision et du PRE
    anticipé ; indépendance approchée entre pas de règlement.

    **Dérivation.** À chaque guichet, ajuster tant que le coût marginal de l'ajustement
    intraday est inférieur à l'espérance de coût d'écart évité ; sinon conserver la
    position et accepter l'écart. L'optimum équilibre coût d'ajustement et espérance de
    pénalité.

Voir aussi : [Équilibrage J-1](equilibrage-da.md) · [Pilotage & marge](pilotage-marge.md).
