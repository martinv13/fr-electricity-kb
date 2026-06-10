# Part énergie

## Principes

La part énergie couvre le coût d'approvisionnement du fournisseur sur les marchés de gros :
produits à terme (annuels, trimestriels, mensuels) et marché spot. Son niveau dépend de la
stratégie de couverture et donc de la formule tarifaire du contrat (prix fixe, à clics,
indexé spot).

Elle intègre la rémunération de deux **primes de risque** portées par le fournisseur :

- **Risque de volume** : écarts entre consommation prévisionnelle et réalisée, qui exposent
  le fournisseur au marché de gros de court terme.
- **Risque de forme** : impossibilité de couvrir exactement le profil horaire du client avec
  les produits standardisés (base, peak), nécessitant l'achat de produits intermédiaires.

Ces primes sont d'autant plus faibles que le client définit précisément ses besoins et
limite ses exigences de flexibilité.

??? quote "Source — cre-guide-bonnes-pratiques · Les coûts commerciaux, les primes de risques et la rémunération du fournisseur"
    > Les deux risques principaux encourus par le fournisseur sont :
    > - risque de « volume » : écarts de consommation par rapport aux prévisions du
    >   portefeuille qui font courir aux fournisseurs un risque d'exposition au marché de
    >   gros de court terme ;
    > - risque de « forme » : le profil de consommation horaire des clients ne peut pas
    >   être couvert au moment de l'engagement du contrat [...]. Des produits
    >   intermédiaires sont donc achetés pour sécuriser l'approvisionnement.

## Formule de calcul

Il n'existe pas de formule unique : la part énergie est le coût moyen pondéré de l'ensemble
des achats effectués par le fournisseur pour couvrir le client, ramené à la consommation
totale prévisionnelle. La construction détaillée figure dans la page
[Pricing](../processus/pricing/index.md).

## À qui le montant est payé

Contreparties de marché lors des achats de couverture : places de marché organisées
(EPEX Spot, EEX) et marché de gré à gré (OTC). La livraison physique de l'énergie transite
par le périmètre d'équilibre du fournisseur auprès de RTE.

## Données d'entrée nécessaires au calcul

- Prévision de consommation du client (courbe de charge, ou profil par type de client)
- Prix des produits à terme (cotations EPEX/EEX) au moment de la couverture
- Hypothèses de couverture : degré de couverture à terme, part laissée au spot
- Prime de risque volume et prime de risque forme (estimées par le fournisseur selon le
  profil et la flexibilité contractuelle du client)

## Temporalité du calcul

- **Contrats à prix fixe** : la part énergie est entièrement fixée au moment du pricing ;
  elle ne varie plus en cours de contrat quelle que soit l'évolution des prix de marché.
- **Contrats indexés spot** : la part énergie est calculée ex post à chaque période de
  facturation, sur la base de l'index de référence contractuel (ex. : prix Day-Ahead EPEX
  moyen mensuel). Le montant définitif n'est connu qu'après la consommation.
- **Contrats à clics** : hybride — chaque tranche est fixée au moment du clic ; la fraction
  non cliquée reste ouverte et sera refacturée au spot ou à un prix de défaut contractuel.

## Temporalité de la facturation et besoin de trésorerie

Le client est facturé périodiquement (en général mensuellement). Pour les offres à prix
fixe, le fournisseur a engagé les achats de couverture progressivement avant et pendant la
période de consommation, créant un besoin de financement des positions à terme (appels de
marge sur les marchés organisés).

## Traitement contractuel / répercussion client

- **Offre fixe** : inclus dans le prix €/MWh contractuel, intégralement supporté par le
  fournisseur entre la date de pricing et la fin du contrat.
- **Offre indexée spot** : refacturé au client selon l'index mensuel contractuel
  (pass-through du prix spot) ; le fournisseur ne conserve que sa marge et ses coûts fixes.
- **Offre à clics** : chaque tranche cliquée est refacturée au prix de clic ; la fraction
  non cliquée est refacturée au spot ou à un prix de défaut contractuel.

## Mécanisme de régularisation

Pour les offres à prix fixe, il n'y a pas de régularisation liée au prix de l'énergie :
le prix est garanti. En revanche, si la consommation réelle s'écarte du prévisionnel
(facturation sur index estimés puis relève), une régularisation de volume intervient à la
relève, mais au prix contractuel fixé.

## Risques fournisseur

- **Risque de volume** (principal) : si la consommation réelle excède la prévision, le
  fournisseur doit acheter le solde au prix spot. À l'inverse, un excédent d'énergie
  achetée doit être revendu, souvent à perte.
- **Risque de forme** : le profil horaire réel du client peut différer du profil couvert,
  exposant le fournisseur à des achats ou ventes spot d'ajustement.
- **Risque de marché en cours de couverture** : pour les contrats à prix fixe, le fournisseur
  couvre progressivement ; les tranches non encore couvertes restent exposées aux
  fluctuations de marché jusqu'à l'achat.

## Références légales / réglementaires

- CRE — Guide des bonnes pratiques de comparaison des offres d'électricité (coûts
  d'approvisionnement, primes de risque)
- Voir [Pricing](../processus/pricing/index.md) pour la méthode interne de construction
  du prix
