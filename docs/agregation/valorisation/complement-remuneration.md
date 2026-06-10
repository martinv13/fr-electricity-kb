# Complément de rémunération (CR)

Régime de soutien dans lequel le producteur **vend lui-même son énergie sur le marché**
et perçoit en complément une **prime** calculée ex-post par rapport à un **prix de
référence de marché (M0)**. C'est le régime de soutien le plus courant pour les
installations ENR confiées à un agrégateur.

Périmètre : cette page décrit le **mécanisme de revenu** CR et le levier de valeur du
taux de capture. Le **trading** qui réalise ce revenu est dans
[Marché](marche.md) et [Équilibrage J-1](../processus/equilibrage-da.md) ; le **partage**
producteur/agrégateur dans [Pricing](../processus/pricing.md).

## Mécanisme prime / M0

Le producteur vend son énergie sur le marché et touche une prime venant compléter cette
recette jusqu'à un niveau de référence. La prime est adossée à un **prix de référence M0**
(moyenne mensuelle du prix spot, déclinée par filière : M0 éolien, M0 solaire, M0
hydraulique, M0 biogaz).

Le M0 est défini par filière dans les arrêtés tarifaires (art. R. 314-12) selon trois
modalités possibles : moyenne des prix day-ahead positifs ou nuls (éventuellement
pondérée par une production représentative), moyenne de prix à terme, ou une combinaison
des deux.

??? quote "Source — legifrance-code-energie · Code de l'énergie, art. R314-38"
    > Le prix de marché de référence M0 i est défini par les arrêtés mentionnés à
    > l'article R. 314-12 pour chaque filière sur le pas de temps i :
    >
    > 1° Soit comme la moyenne des prix positifs et nuls constatés sur la plate-forme de
    > marché organisé français de l'électricité pour livraison le lendemain,
    > éventuellement pondérée par une production représentative des installations au pas
    > horaire ;
    >
    > 2° Soit comme une moyenne de prix à terme de l'électricité sur la plate-forme de
    > marché organisé français de l'électricité, calculée dans les conditions fixées par
    > les arrêtés susmentionnés ;
    >
    > 3° Soit comme une combinaison des 1° et 2°.
    >
    > Ces paramètres sont fixés pour chaque filière par les arrêtés prévus à l'article
    > R. 314-12.

!!! warning "Source à vérifier — Tarif de référence (Te) et niveaux par filière"
    Le tarif de référence Te et ses valeurs numériques par filière (éolien, PV,
    hydraulique, biogaz) sont fixés dans les arrêtés tarifaires (art. R. 314-12) non
    encore ingérés dans la base.

    ??? note "Pistes de sources"
        - **Arrêtés tarifaires CR par filière** : tarif de référence Te, dégressivité,
          conditions d'éligibilité.
        - **CRE / délibérations** : valeurs mensuelles publiées des M0 par filière.

### Prime en période de prix négatifs

Les contrats de complément de rémunération les plus récents **suspendent la prime pendant
les heures de prix spot négatifs** : aucune compensation n'est versée sur ces pas, ce qui
incite à l'arrêt de la production. Cette mécanique est le pendant économique de
l'[obligation d'arrêt en prix négatifs](../obligations/arrets-prix-negatifs.md).

L'énergie prise en compte pour le calcul de la prime (paramètre E dans la formule) est
la somme des volumes sur les **heures à prix positif ou nul** uniquement. Les heures à
prix strictement négatifs sont donc exclues du calcul : aucune prime n'est versée sur
ces heures, quel que soit le volume produit.

??? quote "Source — legifrance-code-energie · Code de l'énergie, art. R314-35"
    > Les paramètres E et Ei représentent, respectivement sur une année civile, le cas
    > échéant calendaire, et sur le pas de temps i, la somme, sur les heures à cours au
    > comptant positif ou nul sur la plate-forme de marché organisé français de
    > l'électricité pour livraison le lendemain, des volumes d'électricité affectés par
    > le gestionnaire de réseau [...] au périmètre d'équilibre désigné par le producteur
    > pour la production de son installation [...].

!!! warning "Source à vérifier — Conditions précises par filière et génération de contrat"
    Les seuils exacts et les générations de contrats concernées par la suspension de la
    prime sont fixés dans les arrêtés tarifaires (art. R. 314-12) non encore ingérés.

    ??? note "Pistes de sources"
        - **Arrêtés tarifaires CR** (clauses « heures à prix négatifs ») et leurs
          modifications successives (Loi APER 2023 et décrets d'application).

## Taux de capture — levier de valeur de l'agrégateur

Pour les installations sous CR, la valeur créée par l'agrégateur se mesure au **taux de
capture** : ratio entre le prix moyen de vente effectif et le prix de marché de référence
(M0 mensuel).

Un taux de capture > 100 % signifie que l'agrégateur vend l'énergie au-dessus du prix
moyen du mois — possible via une stratégie de trading infrajournalier (arbitrage heures
solaires vs heures de pointe) ou via des contrats de gré-à-gré à terme.

Pour l'éolien, le taux de capture est structurellement inférieur à 100 % : la production
est corrélée positivement avec celle des autres parcs éoliens, ce qui fait baisser les
prix spot pendant les épisodes venteux (effet de cannibalisation). L'agrégateur ne peut
pas totalement échapper à cet effet.

!!! warning "Source à vérifier — Effet de cannibalisation et taux de capture éolien"
    Affirmation de marché (corrélation production éolienne / prix spot) à étayer.

    ??? note "Pistes de sources"
        - **RTE — Bilans électriques / études** sur la valeur de marché des ENR.
        - **CRE — Guide des bonnes pratiques** (pratiques de valorisation).

## Forme contractuelle avec l'agrégateur

Le producteur peut déléguer à l'agrégateur la vente sur le marché et le bénéfice de la
prime, contre un service de gestion complète (programmation, trading, optimisation du taux
de capture). Le mode de rémunération du service est décrit en
[Pricing](../processus/pricing.md).

Voir aussi : [Marché](marche.md) · [Pilotage & marge](../processus/pilotage-marge.md).
