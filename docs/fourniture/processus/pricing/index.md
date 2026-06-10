# Pricing — Fourniture

Construction du prix de fourniture pour les clients HTA-BT : agrégation des briques de
coûts, primes de risque (volume et forme), part fixe (abonnement) et allocation du risque
selon la formule tarifaire. Voir [Briques de coûts](../../briques-de-couts/index.md) pour
le détail de chaque composante, [Couverture](../couverture/index.md) pour
l'approvisionnement en gros et [Offres](../../offres/index.md) pour le catalogue d'offres.

---

## Flux de construction du prix

Le prix client résulte d'un enchaînement de transformations de données : des historiques
de consommation aux scénarios, puis aux briques de coûts, agrégées en un prix unitaire.

```mermaid
flowchart TD
  HIST[(Historiques de consommation)] --> SCEN["Scénarios de consommation<br/>— voir Prévision long terme"]
  FORME[/Forme de l'offre demandée/] --> AGG
  SCEN --> ENERGIE["Brique énergie<br/>couverture terme + résiduel J-1"]
  SCEN --> TURPE["Brique TURPE"]
  SCEN --> CAPA["Capacité (contribution)"]
  SCEN --> CEE["CEE"]
  SCEN --> GO["Garanties d'origine"]
  SCEN --> TAXES["Taxes"]
  ENERGIE --> AGG["Agrégation<br/>+ primes de risque + part fixe"]
  TURPE --> AGG
  CAPA --> AGG
  CEE --> AGG
  GO --> AGG
  TAXES --> AGG
  AGG --> PRIX[/"Prix client €/MWh"/]
```

Le détail de chaque brique est décrit dans
[Briques de coûts](../../briques-de-couts/index.md) ; l'approvisionnement de la part
énergie ([couverture à terme](../couverture/index.md) puis résiduel à
l'[équilibrage J-1](../equilibrage-da/index.md)) y est détaillé.

---

## Agrégation des briques de coûts

Le prix contractuel en €/MWh agrège les [briques de coûts](../../briques-de-couts/index.md)
(part énergie, garanties de capacité, CEE, garanties d'origine, coûts commerciaux et marge,
TURPE, taxes). Certaines briques peuvent être intégrées au prix unitaire ou, au contraire,
isolées dans une part fixe (abonnement).

**Point d'attention :** TURPE et taxes étant identiques pour tous les fournisseurs, la
comparaison des offres doit porter sur des bases homogènes (avec ou sans TURPE/taxes).

??? quote "Source — cre-guide-bonnes-pratiques · Le prix de la fourniture d'électricité"
    > les fournisseurs communiquent, dans les contrats, sur un prix unitaire en €/MWh qui
    > englobe les différents coûts du fournisseur. [...] le choix de prix horo-saisonniers
    > (heures pleines/heures creuses, été/hiver) peut être plus adapté à certains clients et
    > leur permet, notamment, d'optimiser leur facture grâce à leur capacité de pilotage de
    > leur consommation.

---

## Primes de risque

Le fournisseur porte deux risques principaux répercutés dans le prix client :

**Risque de volume :** écarts entre consommation prévisionnelle et réalisée, exposant le
fournisseur aux prix de gros de court terme (J-1, intraday). Réduit si le client s'engage
sur un « tunnel » de tolérance volumique.

**Risque de forme :** impossibilité de couvrir exactement le profil horaire avec les
produits standardisés à terme (base, peak, off-peak), imposant l'achat de produits
intermédiaires. Réduit si le client fournit une courbe de charge prévisionnelle précise.

La CRE recommande au client de définir précisément ses besoins en amont afin de limiter
les primes de risque inutilement élevées.

??? quote "Source — cre-guide-bonnes-pratiques · Les coûts commerciaux, les primes de risques et la rémunération du fournisseur"
    > Les deux risques principaux encourus par le fournisseur sont :
    > - risque de « volume » : écarts de consommation par rapport aux prévisions du
    >   portefeuille qui font courir aux fournisseurs un risque d'exposition au marché de
    >   gros de court terme ;
    > - risque de « forme » : le profil de consommation horaire des clients ne peut pas être
    >   couvert au moment de l'engagement du contrat [...]. Des produits intermédiaires sont
    >   donc achetés pour sécuriser l'approvisionnement.

---

## Part fixe (abonnement)

À l'image de l'abonnement des particuliers, les clients de milieu et de haut de portefeuille
acquittent une part fixe, indépendante de la consommation, qui couvre les coûts fixes du
fournisseur. Plus la consommation est élevée, plus l'abonnement est dilué dans la facture.
Un client qui demande un prix uniquement en €/MWh (sans part fixe) transfère au fournisseur
un risque de couverture de ses coûts fixes, généralement compensé par des primes de risque
plus élevées.

??? quote "Source — cre-guide-bonnes-pratiques · L'abonnement"
    > les consommateurs du milieu et haut de portefeuille paient dans leur facture une part
    > fixe indépendante de leur consommation. Cette part permet notamment au fournisseur de
    > couvrir ses coûts fixes. [...] certains consommateurs de haut de portefeuille font
    > explicitement la demande au fournisseur de bénéficier d'un prix uniquement en €/MWh,
    > sans part fixe. Dans ce cas, le fournisseur prend un risque de couverture de ses coûts
    > fixes par les volumes et l'offre peut comporter [...] plus de primes de risques.

---

## Allocation du risque selon la formule tarifaire

Le niveau de prime de risque dépend de la formule tarifaire de la part énergie : plus le
client porte le risque, plus la prime du fournisseur est faible.

| Type | Profil client | Risque porté par |
|---|---|---|
| Prix fixe non révisable | Tout profil | Fournisseur (marché + volume) |
| Prix fixe révisable (hors marché) | PME, collectivités | Fournisseur (marché) ; client (réglementaire) |
| À clics | > ~10 GWh/an | Client choisit les niveaux de couverture |
| Indexé spot | > ~50 GWh/an, flexible | Client (volume et prix) |

??? quote "Source — cre-guide-bonnes-pratiques · Les coûts commerciaux, les primes de risques et la rémunération du fournisseur"
    > Les risques pris par le fournisseur et inclus dans sa rémunération dépendent de la
    > formule tarifaire de la part énergie choisie par le client. À titre indicatif, dans un
    > contrat prix fixe, le fournisseur garantit le prix payé par le client et s'expose donc
    > à un certain nombre de risques qu'il doit rémunérer. À l'inverse, dans un contrat
    > indexé au spot, le risque est davantage porté par le client et la prime de risque du
    > fournisseur est faible.
