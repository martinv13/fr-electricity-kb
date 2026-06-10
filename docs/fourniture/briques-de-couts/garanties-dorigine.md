# Garanties d'origine

## Principes

La garantie d'origine (GO) est un document électronique certifiant qu'une quantité
d'électricité a été produite à partir d'énergies renouvelables ou de cogénération. Elle
ne concerne que les **offres « vertes »** : son coût représente le supplément lié à la
certification de l'origine de l'électricité fournie.

Une GO est émise pour chaque MWh renouvelable produit ; le fournisseur en achète un volume
équivalent à la consommation du client pour certifier l'origine « verte » de son
approvisionnement. Le marché des GO est distinct du marché de l'énergie : acheter une GO
ne modifie pas le mix électrique physique du réseau, mais atteste comptablement d'une
production renouvelable équivalente.

??? quote "Source — cre-guide-bonnes-pratiques · Le prix des garanties d'origine électriques"
    > La garantie d'origine (GO) est un document électronique permettant au consommateur
    > d'avoir la garantie que la production d'électricité est issue d'énergies
    > renouvelables ou de cogénération. Si un fournisseur couvre tout ou partie de
    > l'énergie qu'il vend à un consommateur par des GO, cette quantité est dite
    > « verte ». Le marché des GO permet d'acheter des GO associées à une installation
    > précise, une filière et un emplacement géographique.

## Formule de calcul

Coût (€/MWh) = prix d'achat des GO (€/MWh) × fraction de la consommation couverte

Le prix de la GO est celui du marché secondaire, qui permet de cibler une installation, une
filière (éolien, solaire, hydraulique…) et un pays d'origine.

## À qui le montant est payé

Vendeurs de GO sur le marché secondaire européen : producteurs d'EnR, intermédiaires,
autres fournisseurs. Les transactions sont enregistrées dans les registres nationaux
(en France : GREXEL) interconnectés via l'Association of Issuing Bodies (AIB) pour
les échanges transfrontaliers.

??? warning "Source à vérifier — Registres nationaux et cadre européen des GOs"
    Pistes :

    - **Directive 2018/2001/UE (RED II), art. 19** — article de référence sur les garanties
      d'origine : conditions d'émission, contenu, validité et transfert transfrontalier.
    - **Règlement délégué (UE) 2023/1637** relatif aux registres de garanties d'origine —
      précise les exigences d'interopérabilité entre registres nationaux et le rôle de l'AIB
      (Association of Issuing Bodies).
    - **GREXEL** (registre national français des GOs) : documentation technique disponible
      sur le site grexel.com.

## Données d'entrée nécessaires au calcul

- Volume de consommation du client à couvrir en GO
- Fraction à couvrir (100 % pour une offre verte totale, ou partielle)
- Prix des GO sur le marché, selon la filière et l'origine ciblées par le contrat

## Temporalité du calcul

Le prix des GO est variable et connu seulement au moment de l'achat. Il est généralement
moins volatile que le prix de l'énergie, mais peut connaître des tensions sur certaines
filières ou origines prisées. Au pricing, le fournisseur l'estime à partir des cotations
de marché disponibles.

??? warning "Source à vérifier — Volatilité et cotations du marché des GOs"
    Piste :

    - **AIB — European Renewable Energy Certificate System (RECS) statistics** : publie
      des données de marché sur les volumes et prix des GOs par filière et pays. Accessible
      sur le site aib-net.org.

## Temporalité de la facturation et besoin de trésorerie

Le client est facturé mensuellement (le coût GO est inclus dans le prix €/MWh ou affiché
en ligne séparée). Les GO ont une durée de validité de 12 mois après la date de production ;
le fournisseur les acquiert et les annule selon un calendrier aligné sur la consommation
réelle de son portefeuille.

??? warning "Source à vérifier — Validité de 12 mois et modalités d'annulation"
    Piste :

    - **Directive 2018/2001/UE (RED II), art. 19(4)** — fixe la durée de validité des GOs
      à 12 mois à compter de la date de production de l'unité d'énergie. Les règles AIB
      précisent les modalités d'annulation (cancellation) pour justifier la livraison verte
      auprès des clients.

## Traitement contractuel / répercussion client

- **Supplément vert explicite** : la GO est une ligne séparée dans la facturation, ce qui
  permet au client de visualiser le coût exact de la certification.
- **Inclus dans le prix global** : le fournisseur intègre la GO dans le prix €/MWh de
  l'offre verte ; la ventilation n'est pas visible pour le client.
- **Couverture partielle** : certaines offres certifient seulement une fraction de la
  consommation (ex. 50 % renouvelable), avec un coût proportionnel.

??? warning "Source à vérifier — Pratiques contractuelles offres vertes"
    Piste :

    - **CRE — Guide des bonnes pratiques de comparaison des offres d'électricité** — traite
      des offres vertes et de la transparence sur la couverture en GOs (proportion couverte,
      filière, origine).

## Mécanisme de régularisation

Les GO sont annulées par le fournisseur sur la base de la consommation réelle. Si la
consommation définitive diffère de l'estimation, le fournisseur ajuste ses achats a
posteriori (ou gère l'excédent/déficit en portefeuille). Il n'y a généralement pas de
régularisation transmise au client sur ce poste.

??? warning "Source à vérifier — Pratiques de régularisation client sur les GOs"
    Piste :

    - **CRE — Guide des bonnes pratiques** — pratiques contractuelles standard sur la gestion
      des écarts de volume GO entre estimation et consommation réelle.

## Risques fournisseur

- **Risque prix** : le prix des GO peut évoluer entre le pricing et l'achat effectif,
  comprimant la marge sur ce poste en cas de hausse.
- **Risque de disponibilité** : certaines filières ou origines géographiques peuvent être
  en tension sur le marché secondaire, contraignant le fournisseur à se reporter sur
  d'autres origines ou à payer un premium.

??? warning "Source à vérifier — Tensions d'approvisionnement en GOs"
    Piste :

    - **AIB — Statistiques EECS** (European Energy Certificate System) : données annuelles
      sur les volumes émis, transférés et annulés par pays et par filière, permettant
      d'identifier les tensions d'offre.

- **Risque d'expiration** : les GO achetées en excès ne peuvent pas être reportées au-delà
  de leur délai de validité (12 mois après production).

??? warning "Source à vérifier — Règles d'expiration et de non-report des GOs"
    Piste :

    - **Directive 2018/2001/UE (RED II), art. 19(4)** + **règles AIB/GREXEL** — confirment
      l'absence de mécanisme de report des GOs expirées ; une GO non annulée dans le délai
      est automatiquement invalidée.

## Références légales / réglementaires

- CRE — Guide des bonnes pratiques (section : garanties d'origine)
- Directive 2018/2001/UE (RED II), art. 19 — cadre européen des garanties d'origine
