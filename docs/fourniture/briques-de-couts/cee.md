# CEE — Certificats d'Économies d'Énergie

## Principes

Le dispositif des CEE impose aux fournisseurs d'énergie (« obligés ») d'inciter leurs
clients éligibles à réaliser des économies d'énergie. L'obligation est exprimée en
MWh cumac (énergie cumulée et actualisée) sur une période triennale. Les fournisseurs
peuvent la satisfaire soit par des actions directes (financement de travaux d'efficacité
énergétique chez leurs clients), soit par achat de CEE sur le marché secondaire.

Le coût CEE ne s'applique qu'aux sites assujettis : l'éligibilité dépend de la branche
d'activité du client. Les sites industriels en sont généralement exemptés.

On distingue les **CEE classiques** et les **CEE précarité** (fonctionnement identique,
volumes et prix distincts).

??? quote "Source — cre-guide-bonnes-pratiques · Le prix des certificats d'économie d'énergie"
    > Le prix payé en €/MWh dépend :
    > - du coefficient d'obligation de CEE, identique pour tous les fournisseurs et
    >   communiqué par la DGEC [...] ;
    > - du prix d'achat des CEE pour le fournisseur. Celui-ci peut varier d'un fournisseur
    >   à l'autre.
    > À partir du produit du prix en €/MWhcumac et du coefficient d'obligation, il est
    > possible de calculer le coût du CEE en €/MWh en cas d'éligibilité du site.

## Formule de calcul

**Coût (€/MWh) = coefficient d'obligation (MWh cumac / MWh) × prix d'achat des CEE
(€/MWh cumac)**

- Le **coefficient d'obligation** est identique pour tous les fournisseurs et communiqué
  par la DGEC. *(À titre indicatif : 0,478 MWh cumac/MWh pour le CEE classique en 2023.)*
- Le **prix d'achat** varie d'un fournisseur à l'autre selon sa stratégie d'acquisition
  (marché secondaire, actions propres...).

## À qui le montant est payé

En cas d'achat sur le **marché secondaire** des CEE : aux vendeurs de certificats (autres
obligés excédentaires, éligibles ayant réalisé des actions). Le règlement s'effectue via
la plateforme nationale des CEE (registre EMMY géré par la DGEC).

??? warning "Source à vérifier — Registre EMMY et procédures d'achat"
    Pistes :

    - **Code de l'énergie, art. L. 221-7** — institue le registre national des CEE et les
      modalités de dépôt et d'échange des certificats.
    - **Arrêté du 29 novembre 2019** relatif aux modalités d'application du dispositif des
      CEE — précise les règles de fonctionnement du registre EMMY et les procédures
      d'acquisition et de cession de certificats.

## Données d'entrée nécessaires au calcul

- Volume de consommation annuel éligible du client (en MWh), base de l'obligation
  proportionnelle
- Coefficient d'obligation de la période triennale en cours (publié par la DGEC)
- Prix d'achat des CEE sur le marché secondaire (prix spot ou forward)
- Éligibilité du site au dispositif CEE (code NAF du client, à vérifier auprès de la DGEC)

## Temporalité du calcul

- Le **coefficient d'obligation** est fixé pour toute la période triennale par la DGEC et
  connu à l'avance.
- Le **prix des CEE** est variable et connu avec certitude seulement au moment de l'achat.
  Au pricing, le fournisseur l'estime à partir des cotations de marché ; l'incertitude
  augmente avec l'horizon de temps du contrat.
- Le **volume de CEE à acquérir** ne sera définitivement connu qu'en fin de période
  triennale (obligation basée sur les ventes réelles cumulées).

??? warning "Source à vérifier — Modalités de calcul de l'obligation triennale"
    Piste :

    - **Code de l'énergie, art. L. 221-1 et R. 221-1 et s.** — définissent l'obligation
      triennale, son assiette (ventes aux consommateurs finals éligibles) et les modalités
      de calcul du volume de CEE à déposer en fin de période.

## Temporalité de la facturation et besoin de trésorerie

Le fournisseur facture le coût CEE au client mensuellement (inclus dans le prix €/MWh),
mais les achats de CEE et le dépôt de l'obligation s'effectuent à l'échelle de la période
triennale. Il existe donc un décalage entre la collecte des revenus CEE auprès du client
et le paiement effectif des CEE sur le marché : le fournisseur lisse ses achats de CEE
sur la période ou les anticipe.

## Traitement contractuel / répercussion client

- **Inclus dans le prix €/MWh** (pratique courante) : le coût estimé est lissé sur toute
  la durée du contrat. Le fournisseur supporte le risque de variation du prix des CEE
  entre le pricing et les achats effectifs.
- **Pass-through** (moins courant) : la charge effective est répercutée selon les achats
  réels de CEE, transférant le risque prix au client.

??? warning "Source à vérifier — Pratiques contractuelles de répercussion des CEE"
    Piste :

    - **CRE — Guide des bonnes pratiques de comparaison des offres d'électricité** — aborde
      les pratiques contractuelles relatives aux composantes variables telles que les CEE,
      notamment les modalités de pass-through ou d'inclusion dans le prix fixe.

## Mécanisme de régularisation

Il n'existe pas de mécanisme de régularisation standard entre le fournisseur et le client
sur les CEE : le fournisseur honore son obligation triennale de façon globale, et le coût
unitaire inclus dans le prix client est une estimation qui n'est pas régularisée ex post
sauf clause contractuelle explicite. La régularisation formelle se fait au niveau du
fournisseur vis-à-vis du registre EMMY (dépôt des certificats en fin de période).

??? warning "Source à vérifier — Modalités de dépôt et régularisation triennale"
    Pistes :

    - **Code de l'énergie, art. L. 221-7** — décrit les obligations de dépôt des CEE auprès
      du registre EMMY en fin de période triennale.
    - **Arrêté du 29 novembre 2019** — précise les délais et modalités de dépôt des
      certificats pour honorer l'obligation.

## Risques fournisseur

- **Risque prix** : le prix d'achat des CEE peut être supérieur à l'estimation au pricing,
  réduisant d'autant la marge sur ce poste.
- **Risque de volume** : si les ventes sont plus importantes que prévu, l'obligation
  triennale augmente et des CEE supplémentaires doivent être acquis.
- **Risque de classification** : un site initialement considéré comme assujetti peut être
  reclassé (changement d'activité, erreur initiale), ou inversement.

??? warning "Source à vérifier — Critères d'assujettissement au dispositif CEE"
    Piste :

    - **Code de l'énergie, art. L. 221-1** + **arrêté du 25 octobre 2011 modifié** relatif
      aux caractéristiques des attestations sur l'honneur pour les CEE — précisent les
      critères d'éligibilité (code NAF, seuils de consommation) et les obligations
      d'information du client vers le fournisseur.

- **Risque de pénalité** : en cas de non-respect de l'obligation triennale, une pénalité
  réglementaire s'applique.

??? warning "Source à vérifier — Montant et conditions de la pénalité CEE"
    Piste :

    - **Code de l'énergie, art. L. 221-7** — fixe le niveau de pénalité en cas de
      non-respect de l'obligation triennale (0,02 €/kWhcumac manquant à la date de clôture
      de la période).

## Références légales / réglementaires

- DGEC — Coefficient d'obligation triennale CEE
- [Obligations — CEE](../obligations/index.md#cee-certificats-deconomies-denergie) pour le
  cadre de l'obligation triennale, les voies de conformité et les pénalités
