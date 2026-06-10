# Accise sur l'électricité

## Principes

L'accise sur l'électricité est la fraction de l'accise sur les énergies (CIBS,
art. L. 312-1) applicable à l'électricité. Dénommée **TICFE** (taxe intérieure sur la
consommation finale d'électricité) jusqu'au 31 décembre 2021, elle a été renommée lors de
la recodification par l'ordonnance 2021-1843. Elle est acquittée par les **fournisseurs**
sur les quantités d'électricité livrées aux consommateurs finals (art. L. 312-13 et
L. 312-89 CIBS).

??? quote "Source — ecologie-gouv/guide-fiscalite-energies · § II.1 Accise sur l'électricité"
    > Depuis le 1er janvier 2022, l'accise perçue sur l'électricité ne relève plus du code
    > des douanes. [...] L'accise sur l'électricité est acquittée par les fournisseurs
    > d'électricité, sur la base des quantités d'électricité livrées aux consommateurs finals
    > (articles L. 312-13 et L. 312-89 du CIBS).

## Formule de calcul

Accise (€) = tarif (€/MWh) × volume livré (MWh)

Tarifs normaux en vigueur du 1er février au 31 juillet 2026 :

| Catégorie | Tarif (€/MWh) |
|---|---|
| Ménages et assimilés (activités éco. ≤ 36 kVA) | 30,85 |
| PME (36 kVA < puissance ≤ 250 kVA) | 26,58 |
| Haute puissance (> 250 kVA) | 26,58 *(aligné sur PME depuis le 1er août 2025)* |

??? quote "Source — ecologie-gouv/guide-fiscalite-energies · Annexe 2 — Tarifs normaux électricité"
    > Electricité en €/MWh [...] Du 1er février 2026 au 31 juillet 2026 :
    > Ménages (puissance ≤ 250 kVA) et assimilés (activités économiques avec puissance
    > ≤ 36 kVA) : 30,85. Petites et moyennes entreprises (36 kVA < puissance ≤ 250 kVA) :
    > 26,58. Haute puissance (puissance > 250 kVA) : [aligné PME].

Des **tarifs réduits** s'appliquent sur justification à certaines activités ; le client doit
en informer son fournisseur :

| Activité | Tarif réduit (€/MWh) |
|---|---|
| Transport guidé de personnes et de marchandises | 0,5 |
| Double usage, fabrication de produits minéraux non métalliques, production très intensive | 0 |
| Centres de stockage de données | 10 |
| Industries électro-intensives (selon niveau d'intensité énergétique) | 0 à 5,5 |

## À qui le montant est payé

À l'administration fiscale (DGFiP). Le fournisseur est le redevable légal : il déclare et
acquitte l'accise, puis la répercute au client.

??? warning "Source à vérifier — Procédure déclarative et redevable"
    La qualité de redevable légal du fournisseur est couverte par la citation ci-dessus
    (CIBS, art. L. 312-89). Pour la procédure de déclaration et le circuit de paiement à
    la DGFiP :

    - **BOFiP — BOI-ACCISES-ELEC** (Bulletin Officiel des Finances Publiques, accises sur
      l'électricité) : décrit les obligations déclaratives, la procédure auprès de la DGFiP
      et les modalités de paiement.

## Données d'entrée nécessaires au calcul

- Volume d'électricité livré au client (en MWh), par période de facturation
- Catégorie tarifaire du client : puissance souscrite, nature de l'activité (code NAF)
- Justificatifs de tarif réduit fournis par le client (attestation, données de production…)
  si applicable

## Temporalité du calcul

- Le **tarif** est fixé par la loi (LFI ou arrêté) et connu à l'avance pour la période
  applicable. Des changements en cours d'année sont possibles (cf. transitions 2025 et 2026).
- Le **volume livré** n'est définitivement connu qu'après la période de consommation
  (relevé ou télérelève).
- Pour le **pricing**, le tarif applicable est connu ; l'incertitude porte sur les éventuels
  changements législatifs futurs (risque politique) et sur la catégorie tarifaire du client
  si celle-ci peut évoluer (modification de puissance souscrite, changement d'activité).

## Temporalité de la facturation et besoin de trésorerie

Le fournisseur facture l'accise au client mensuellement ou bimestriellement. La périodicité
de déclaration et de paiement à la DGFiP dépend du statut fiscal du fournisseur.

??? warning "Source à vérifier — Périodicité de déclaration de l'accise"
    Pistes :

    - **CIBS, art. L. 312-89 et s.** — dispositions relatives aux obligations déclaratives
      et aux délais de paiement de l'accise sur l'électricité.
    - **BOFiP — BOI-ACCISES-ELEC** — précise la périodicité déclarative (mensuelle ou
      trimestrielle selon le volume) et les échéances de paiement applicables aux
      fournisseurs d'électricité.

Le décalage entre la collecte de l'accise auprès des clients et le paiement à l'État peut
générer un flottant de trésorerie positif pour le fournisseur.

## Traitement contractuel / répercussion client

Pass-through obligatoire : l'accise est une taxe réglementée, refacturée intégralement
au client au tarif légal applicable. La **responsabilité de la classification** repose sur
le fournisseur, qui doit appliquer le bon tarif sur la base des informations transmises
par le client. En cas de mauvaise classification, le risque de redressement fiscal pèse
sur le fournisseur.

??? warning "Source à vérifier — Responsabilité du fournisseur pour la classification tarifaire"
    Pistes :

    - **CIBS, art. L. 312-89 et s.** — obligations du redevable (le fournisseur) en matière
      de vérification du tarif applicable.
    - **Guide fiscal des énergies — ecologie-gouv, § II.1** (source déjà dans la base) :
      précise les obligations d'information du client et du fournisseur pour l'application
      des tarifs réduits.

Les contrats à prix fixe incluent généralement une **clause de révision fiscale** permettant
de répercuter au client toute modification législative du tarif d'accise en cours de
contrat.

??? warning "Source à vérifier — Clause de révision fiscale dans les contrats"
    Piste :

    - **CRE — Guide des bonnes pratiques de comparaison des offres d'électricité** — traite
      des clauses contractuelles de révision liées aux évolutions réglementaires et fiscales.

## Mécanisme de régularisation

Si la consommation est facturée sur index estimés puis régularisée à la relève réelle,
l'accise est régularisée dans les mêmes proportions. En cas de changement de catégorie
tarifaire du client (modification de puissance souscrite, changement d'activité), une
régularisation peut intervenir sur les périodes concernées, sous réserve de prescription.

??? warning "Source à vérifier — Délai de prescription et régularisation de l'accise"
    Piste :

    - **Livre des procédures fiscales (LPF), art. L. 176** — fixe le délai de reprise de
      l'administration pour les droits indirects (en général 3 ans), ce qui borne la
      rétroactivité d'une régularisation de catégorie tarifaire.

## Risques fournisseur

- **Risque de classification** : application d'un tarif erroné (normal vs réduit) ; le
  fournisseur supporte le redressement fiscal si le tarif appliqué au client était trop
  faible. Le risque est accru pour les clients à tarif réduit dont la situation peut évoluer.
- **Risque législatif** : modification du tarif en cours de contrat à prix fixe sans clause
  de révision fiscale — le fournisseur ne peut alors pas répercuter la hausse.
- **Risque de trésorerie** : limité, et généralement positif (flottant entre collecte et
  paiement à l'État).

## Références légales / réglementaires

- CIBS, art. L. 312-1 et s. (accise sur les énergies), L. 312-13 et L. 312-89 (accise
  sur l'électricité)
- Guide fiscal des énergies — Ministère de la Transition écologique, § II.1 et Annexe 2
- LFI 2025, art. 20 (alignement des tarifs haute puissance sur PME depuis le 1er août 2025)
