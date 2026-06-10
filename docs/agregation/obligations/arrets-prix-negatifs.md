# Arrêts en prix négatifs

Dispositif incitatif et réglementaire conduisant les installations sous soutien public à
**ne pas injecter** (ou à s'arrêter) pendant les heures de prix spot négatifs : la prime de
complément de rémunération n'est pas versée sur ces heures, et une prime compensatoire peut
être attribuée aux installations qui se sont effectivement arrêtées.

Périmètre : cette page décrit **les règles** et leur champ d'application. La mise en œuvre
opérationnelle (détection, exécution, reprise) est en
[Pilotage des arrêts prix négatifs](../processus/pilotage-arrets-prix-negatifs.md) ; le
pendant économique pour l'agrégateur en
[Complément de rémunération](../valorisation/complement-remuneration.md#prime-en-période-de-prix-négatifs).

## Principe : exclusion des heures à prix négatifs du calcul de la prime

Dans le régime de **complément de rémunération**, l'énergie prise en compte pour le calcul
de la prime à l'énergie est définie comme la somme des volumes sur les **heures à cours au
comptant positif ou nul** sur la plate-forme de marché organisé français. Les heures à prix
strictement négatifs sont donc **exclues** du calcul : aucune prime n'est versée sur ces
heures, quel que soit le volume produit.

??? quote "Source — legifrance-code-energie · Code de l'énergie, art. R314-35"
    > Les paramètres E et Ei représentent, respectivement sur une année civile, le cas
    > échéant calendaire, et sur le pas de temps i, la somme, sur les heures à cours au
    > comptant positif ou nul sur la plate-forme de marché organisé français de l'électricité
    > pour livraison le lendemain, des volumes d'électricité affectés par le gestionnaire de
    > réseau [...] au périmètre d'équilibre désigné par le producteur pour la production de
    > son installation [...].

Cela signifie qu'en période de prix négatifs, l'injection n'est pas rémunérée par la prime —
**l'incitation économique à s'arrêter est directe**.

## Prime compensatoire pour les installations qui s'arrêtent

Si le nombre d'heures de prix strictement négatifs dépasse un seuil défini pour chaque
filière dans les arrêtés tarifaires (art. R. 314-12), l'installation qui **n'a pas produit**
pendant ces heures peut recevoir une **prime compensatoire**, dans la limite d'un nombre
d'heures de fonctionnement de référence annuel.

??? quote "Source — legifrance-code-energie · Code de l'énergie, art. R314-39"
    > Si le nombre d'heures de prix strictement négatifs constaté sur une année civile ou
    > calendaire suivant la référence retenue en application du I de l'article R. 314-33 est
    > supérieur à un nombre d'heures, consécutives ou non, défini pour chaque filière dans les
    > arrêtés prévus à l'article R. 314-12, l'installation qui n'a pas produit pendant ces
    > heures peut recevoir une prime dans la limite d'un nombre d'heures de fonctionnement de
    > référence de l'installation sur l'année. Le niveau de cette prime ainsi que ses modalités
    > d'attribution sont définies dans les arrêtés susmentionnés.

## Seuils par filière et obligations dans les arrêtés tarifaires

Le seuil d'heures déclenchant la prime compensatoire et les conditions précises d'arrêt
(seuil de puissance, générations de contrats visées) sont fixés **par filière** dans les
arrêtés tarifaires (arrêtés mentionnés à l'art. R. 314-12). Ces arrêtés ne sont pas encore
ingérés dans la base.

!!! warning "Source à vérifier — Seuils filières et conditions d'obligation d'arrêt"
    Les arrêtés tarifaires OA et CR par filière (PV, éolien, hydraulique, biogaz) précisent
    les seuils d'heures de prix négatifs, les conditions d'arrêt effectif et les sanctions
    éventuelles.

    ??? note "Pistes de sources"
        - **Arrêtés tarifaires CR par filière** (mentionnés à l'art. R. 314-12 du code de
          l'énergie) : seuil d'heures, conditions d'arrêt, prime compensatoire.
        - À ingérer via `/add-source` pour les filières prioritaires (éolien, PV).

## Articulation avec les limitations réseau

L'arrêt en prix négatifs (signal **économique**) se distingue des **limitations sur ordre
du gestionnaire de réseau** (signal **technique** de congestion). Ces dernières peuvent
ouvrir droit à indemnisation et suivent un régime distinct, documenté par RTE dans son
offre de service d'indemnisation.

!!! warning "Source à vérifier — Indemnisation des limitations réseau"
    Conditions et modalités d'indemnisation des limitations sur ordre du GRT/GRD.

    ??? note "Pistes de sources"
        - **RTE — Indemnisation des limitations ENR**
          (`rte-offres-service/indemnisation-limitations-enr`).

Voir aussi : [Pilotage des arrêts prix négatifs](../processus/pilotage-arrets-prix-negatifs.md).
