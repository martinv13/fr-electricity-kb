# CTA — Contribution tarifaire d'acheminement

## Principes

La CTA (Contribution Tarifaire d'Acheminement) est une taxe affectée à la **CNIEG** (Caisse
Nationale des Industries Électriques et Gazières) pour financer les droits spécifiques de
retraite des personnels des industries électriques et gazières. Elle est calculée en
pourcentage de la **part fixe hors taxe du TURPE**.

??? quote "Source — ecologie-gouv/guide-fiscalite-energies · § I.2 CTA"
    > La CTA (Contribution Tarifaire d'Acheminement) [...] Les taux de la CTA sont fixés
    > par arrêté et constituent un pourcentage de la part fixe hors taxe du tarif
    > d'utilisation des réseaux de transport et de distribution d'électricité (TURPE) [...]
    > L'arrêté du 28 janvier 2026, modifiant l'arrêté du 20 juillet 2021 a abaissé les taux
    > de CTA pour les consommations d'électricité à compter du 1er février 2026.
    > [...] Consommateurs raccordés au réseau public de transport ou à un réseau public de
    > distribution de tension ≥ 50 kV : 5 %. Autres consommateurs raccordés aux réseaux
    > publics de distribution : 15 %.

## Formule de calcul

CTA = taux × part fixe HT du TURPE

Taux en vigueur depuis le 1er février 2026 (arrêté du 28 janvier 2026) :

| Segment | Taux |
|---|---|
| Raccordement au réseau de transport (HTB ≥ 50 kV) | 5 % |
| Raccordement au réseau de distribution (HTA-BT) | 15 % |

La **part fixe HT du TURPE** comprend les composantes forfaitaires (CG, CC) et exclut les
composantes variables (CS énergie, CMDPS, CER).

??? warning "Source à vérifier — Périmètre exact de la part fixe TURPE"
    Piste :

    - **CRE — Délibération n°2025-40 portant TURPE 7 HTA-BT** — la structure tarifaire
      détaille quelles composantes sont forfaitaires (fixes) et lesquelles sont assises sur
      la consommation ou les dépassements (variables). La définition réglementaire de la
      « part fixe » applicable à la CTA figure dans les textes instituant la CTA.
    - **Code de l'énergie, art. L.341-6** — articles relatifs à la CTA et à son assiette.

## À qui le montant est payé

À la **CNIEG**, via le gestionnaire de réseau (GRD ou RTE) qui centralise la collecte. Le
fournisseur reverse la CTA au GRD dans le cadre du règlement de la facture TURPE, et le
GRD la reverse ensuite à la CNIEG.

??? warning "Source à vérifier — Circuit de reversement fournisseur → GRD → CNIEG"
    Pistes :

    - **Loi n°2004-803 du 9 août 2004**, art. 18 — article fondateur de la CTA, décrit le
      mécanisme de collecte et d'affectation à la CNIEG.
    - **Code de l'énergie, art. L.341-6** — reprend les dispositions sur la CTA et son
      circuit de recouvrement.

## Données d'entrée nécessaires au calcul

- Montant de la part fixe HT du TURPE du client (CG + CC, et le cas échéant terme
  tarifaire spécifique compteur)
- Taux applicable selon le niveau de raccordement du client (transport HTB ou
  distribution HTA-BT)

## Temporalité du calcul

- Le **taux** est fixé par arrêté ministériel et connu à l'avance.
- La **base de calcul** (part fixe HT du TURPE) est connue dès la publication des tarifs
  TURPE par la CRE.
- Le montant de CTA est donc déterminable avec précision dès la publication du TURPE
  applicable, ce qui en fait une composante calculable au moment du pricing.
- Attention aux **changements de taux en cours d'année** (ex. : passage au 1er février 2026) :
  une proratisation est nécessaire dans les factures de la période de transition.

## Temporalité de la facturation et besoin de trésorerie

La CTA est facturée au client avec la même périodicité que le TURPE (mensuelle ou
bimestrielle). Elle est collectée en même temps que le TURPE et reversée avec la même
fréquence : le besoin de trésorerie est négligeable.

## Traitement contractuel / répercussion client

Pass-through obligatoire : la CTA est une taxe réglementée, refacturée au client à
l'identique. Elle ne peut pas être absorbée dans la marge du fournisseur. Elle apparaît
sur la facture en ligne dédiée ou agrégée avec le TURPE.

## Mécanisme de régularisation

La CTA suit la régularisation du TURPE : toute correction de la part fixe du TURPE entraîne
une correction proportionnelle de la CTA (note de crédit ou facture complémentaire).

## Risques fournisseur

- Quasi-nul en régime normal : montant calculable à l'avance, pass-through obligatoire,
  faible volatilité.
- **Risque de transition tarifaire** : un changement de taux en cours d'année (comme au
  1er février 2026) crée un risque de facturation incorrecte si les systèmes de facturation
  ne sont pas mis à jour à temps.

## Références légales / réglementaires

- Arrêté du 28 janvier 2026 modifiant l'arrêté du 20 juillet 2021 (taux CTA en vigueur
  depuis le 1er février 2026)
- Guide fiscal des énergies — Ministère de la Transition écologique, § I.2
