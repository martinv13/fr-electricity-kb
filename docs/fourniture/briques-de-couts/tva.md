# TVA

## Principes

La TVA (taxe sur la valeur ajoutée) s'applique sur l'ensemble de la facture d'électricité
au taux normal de **20 %** depuis le **1er août 2025** (LFI 2025, art. 20), quelle que
soit la puissance souscrite. Conformément à la directive 2006/112/CE, la TVA s'applique
sur une base incluant les autres taxes (TURPE, CTA, accise), qui entrent dans l'assiette.
La hausse de TVA pour les clients ≤ 36 kVA a été compensée par une baisse à due concurrence
du tarif d'accise.

??? quote "Source — ecologie-gouv/guide-fiscalite-energies · § I.1 TVA applicable aux énergies"
    > Depuis le 1er août 2025, et en application de l'article 20 de la loi de finances pour
    > 2025, le taux normal de TVA s'applique sur toute la facture, quelle que soit la
    > puissance souscrite. [...] Ces hausses de taux de TVA ont été compensées par une baisse
    > à due concurrence du tarif de l'accise.

??? quote "Source — cre-guide-bonnes-pratiques · Les taxes *(terminologie pré-2022)*"
    > Les taxes et contributions payées sur la facture d'électricité sont la contribution
    > tarifaire d'acheminement (CTA), la taxe intérieure sur la consommation finale
    > d'électricité (TICFE) et taxe sur la valeur ajoutée (TVA). Le niveau de ces taxes
    > est identique pour tous les fournisseurs. La CRE appelle les consommateurs à être
    > attentifs aux taux réduits qui leur sont applicables selon leur code NAF.

## Formule de calcul

TVA (€) = 20 % × total HT de la facture

Le **total HT** comprend l'ensemble des composantes de la facture :

- Part énergie HT
- Contribution au mécanisme de capacité HT
- CEE HT
- Garanties d'origine HT (si offre verte)
- Coûts commerciaux et marge HT
- TURPE HT
- CTA (incluse dans la base TVA bien qu'elle soit elle-même une taxe)
- Accise sur l'électricité (incluse dans la base TVA)

## À qui le montant est payé

À la **DGFiP** (Direction Générale des Finances Publiques). Le fournisseur collecte la TVA
pour le compte de l'État et la reverse selon son régime de déclaration (mensuel pour les
grands fournisseurs, trimestriel pour les petits).

??? warning "Source à vérifier — Périodicité de déclaration TVA"
    Piste :

    - **Code général des impôts, art. 287** — fixe les régimes de déclaration et de paiement
      de la TVA selon le chiffre d'affaires (régime simplifié trimestriel / régime normal
      mensuel). La périodicité applicable au fournisseur dépend de son régime fiscal propre.

## Données d'entrée nécessaires au calcul

- Total HT de toutes les composantes de la facture
- Statut TVA du client : assujetti (droit à déduction → prix contractuel toujours HT) ou
  non assujetti (ménages → prix TTC)

## Temporalité du calcul

Le taux de TVA est fixé par la loi et connu à l'avance. Le montant exact de TVA n'est connu
qu'après établissement du montant HT définitif, lui-même dépendant des volumes réels.
Pour le pricing, la TVA est calculée mécaniquement une fois le HT estimé ; elle ne
constitue pas une source d'incertitude propre.

## Temporalité de la facturation et besoin de trésorerie

Le fournisseur facture la TVA au client avec la même périodicité que le reste de la facture
(mensuelle ou bimestrielle). Il la reverse à la DGFiP selon son régime fiscal. Le fournisseur
déduit la TVA sur ses propres achats (énergie, TURPE…), ce qui réduit le flux net à reverser
à l'État. Le flottant net de trésorerie est donc limité.

## Traitement contractuel / répercussion client

Toujours facturée en sus du HT : le fournisseur collecte la TVA pour le compte de l'État.
Le prix contractuel est systématiquement exprimé **HT** pour les clients professionnels
assujettis (qui la récupèrent via leur propre déclaration TVA) et **TTC** pour les clients
non assujettis (particuliers, certaines collectivités).

## Mécanisme de régularisation

Toute correction du montant HT (régularisation de volume, note de crédit) entraîne une
correction proportionnelle de la TVA. La déclaration TVA mensuelle ou trimestrielle
constitue le mécanisme de réconciliation avec l'État.

## Risques fournisseur

- Pratiquement nul : la TVA est collectée pour le compte de l'État et entièrement
  déductible sur les achats.
- Risque de changement de taux en cours de contrat (rare, mais possible via une LFI) si
  le contrat ne prévoit pas de clause de révision fiscale.

??? warning "Source à vérifier — Clause de révision fiscale dans les contrats"
    Piste :

    - **CRE — Guide des bonnes pratiques de comparaison des offres d'électricité** — traite
      des clauses contractuelles standard, dont la possibilité d'inclure des clauses de
      révision permettant de répercuter les modifications législatives fiscales
      (TVA, accise) en cours de contrat.

## Références légales / réglementaires

- LFI 2025, art. 20 (taux normal 20 % depuis le 1er août 2025)
- Directive 2006/112/CE (les taxes entrent dans l'assiette TVA)
- Guide fiscal des énergies — Ministère de la Transition écologique, § I.1
