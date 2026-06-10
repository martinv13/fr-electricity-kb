# Pilotage & marge

Consolidation du compte de résultat de l'activité d'agrégation et pilotage du risque :
suivi des recettes (marché, prime CR, capacité, services système) nettes des coûts
(écarts, SI, garanties, frais RTE/GRD), et boucle de retour vers le pricing.

Périmètre : ce processus **mesure et pilote** la marge réalisée et le risque. Il ne décrit
pas la construction du prix (voir [Pricing](pricing.md)) ni la mécanique de facturation
(voir [Facturation](facturation.md)).

Entrées :

- Recettes consolidées par site et par régime (issues de la [facturation](facturation.md)).
- Coûts d'écarts réalisés (PRE), coûts SI, garanties, frais RTE/GRD (voir
  [Pricing — Structure de coûts](pricing.md#structure-de-coûts-de-lagrégateur)).

Sorties :

- Compte de résultat par portefeuille / par site.
- Indicateurs de risque (taux de capture, coût d'écart unitaire, exposition résiduelle).
- Retours vers le [pricing](pricing.md) (réajustement des primes de risque).

## Déroulement

1. **Consolider** les recettes et coûts par site et par régime de valorisation.
2. **Suivre** les indicateurs clés : taux de capture vs M0 (voir
   [Complément de rémunération](../valorisation/complement-remuneration.md#taux-de-capture--levier-de-valeur-de-lagrégateur)),
   coût d'écart unitaire, marge nette par MW.
3. **Analyser** les écarts au budget (qualité de prévision, tendance système, prix capturés)
   et les opportunités commerciales perdues (voir
   [Développement commercial](developpement-commercial.md)).
4. **Réinjecter** les enseignements dans le [pricing](pricing.md) (calibrage des primes de
   risque par filière).

!!! abstract "Dérivation — Marge d'agrégation (méthodologie interne)"
    Méthode raisonnée (math + logique), sans source externe ; prémisses sourcées ci-dessous.

    **Prémisses sourcées.** Les recettes proviennent des régimes de
    [valorisation](../valorisation/index.md) ; les coûts (écarts au PRE, frais RTE, accès
    plateforme Enedis) sont sourcés en
    [Pricing — Structure de coûts](pricing.md#structure-de-coûts-de-lagrégateur).
    ??? quote "Source — voir Pricing / Équilibrage J-1"
        > Coûts d'écarts (PRE), frais RTE (77 €/mois, 7,5 €/programme) et accès Services aux
        > RE Enedis (213–1 280 €/mois) sont sourcés en
        > [Pricing](pricing.md) et [Équilibrage J-1](equilibrage-da.md).

    **Hypothèses.** Affectation analytique des coûts communs par site ; indépendance
    approchée des aléas entre sites d'un portefeuille diversifié.

    **Dérivation.** Marge = Σ recettes (marché + prime + capacité + MA) − Σ coûts (écarts +
    SI + garanties + frais) ; la diversification du portefeuille réduit la variance de
    l'agrégat des écarts, donc le coût d'écart espéré par MW.

Voir aussi : [Pricing](pricing.md) · [Facturation](facturation.md).
