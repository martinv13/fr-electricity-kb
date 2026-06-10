# Risques financiers

Gestion des deux familles de risques financiers du fournisseur-RE : le **risque crédit
client** (impayés, cautions) et le **risque de marché et de contrepartie** lié aux
positions de couverture (collatéral, appels de marge). Voir
[Facturation](../facturation/index.md#recouvrement) pour le recouvrement et
[Couverture](../couverture/index.md) pour les positions de marché.

---

## Vue d'ensemble

```mermaid
flowchart TD
  subgraph CRED["Risque crédit client"]
    SCOR["Scoring / évaluation solvabilité"] --> GAR{"Garantie requise ?"}
    GAR -- oui --> CAUT["Caution / dépôt de garantie"]
    GAR -- non --> SUIVI["Suivi des paiements"]
    CAUT --> SUIVI
    SUIVI --> IMP{"Impayé ?"}
    IMP -- non --> OK["Encaissement normal"]
    IMP -- oui --> REC["Relance & recouvrement"]
    REC --> PROV["Provision / contentieux"]
  end
  subgraph MKT["Risque de marché & contrepartie"]
    POS["Positions sur marchés à terme"] --> MARGE["Appels de marge / collatéral"]
    POS --> CTP{"Contrepartie OTC ?"}
    CTP -- oui --> LIMIT["Limites de contrepartie"]
    CTP -- non --> CLEAR["Compensation (clearing) en bourse"]
  end
```

---

## Risque crédit client

À la contractualisation, le prospect fait l'objet d'une évaluation de solvabilité
(voir [Développement commercial](../developpement-commercial/index.md#qualification-et-solvabilite)).
Selon le résultat, le fournisseur peut exiger une **caution** ou un **dépôt de garantie**.

En cours de contrat, les impayés sont suivis dans le cadre du cycle de facturation. Le
délai de paiement légal pour les clients professionnels est de **30 jours** (ou 45 jours
fin de mois selon les conditions générales), avec pénalités de retard de plein droit. Le
recouvrement des factures, y compris des factures rectificatives émises par Enedis dans le
cadre du Contrat Unique, incombe au fournisseur — voir
[Facturation](../facturation/index.md#recouvrement).

??? quote "Source — enedis-documentation · Enedis-MOP-CF_043e — Rectification des consommations"
    > Dans le cadre de l'exécution du Contrat Unique, le Fournisseur est chargé du
    > recouvrement de la facture rectificative.

---

## Risque de marché et contrepartie

Les achats de couverture sur les marchés à terme (voir [Couverture](../couverture/index.md))
exposent le fournisseur à deux risques financiers :

- **Risque de marché / collatéral** : les positions à terme négociées en bourse sont
  soumises à des **appels de marge** (dépôts de garantie réévalués selon le prix de marché),
  qui mobilisent de la trésorerie tant que les positions sont ouvertes.
- **Risque de contrepartie** : pour les transactions de gré à gré (OTC), le défaut d'une
  contrepartie est encadré par des **limites de contrepartie** ; les transactions en bourse
  sont au contraire compensées par une chambre de compensation (clearing).

En tant que **Responsable d'Équilibre**, le fournisseur doit en outre remettre à RTE une
**Garantie Financière** sécurisant son encours — une garantie à première demande, complétée
le cas échéant par un dépôt de liquidités. Il s'agit d'un collatéral réglementé envers RTE
(distinct des appels de marge des bourses) : son défaut peut conduire à la suspension puis
à la résiliation de l'accord de participation RE.

??? quote "Source — rte-regles-marche · RM 3 — §3.O Sécurisation financière du dispositif RE"
    > Un mécanisme de sécurisation financière du dispositif RE, reposant sur une Garantie
    > Financière remise par le RE, est mis en place dans le cadre du présent Chapitre.
    >
    > La Garantie Financière est obligatoirement constituée d'une Garantie à première demande
    > conforme au modèle figurant dans les Dispositions Générales. La Garantie Financière
    > peut, le cas échéant, être complétée par un ou plusieurs Dépôt(s) de Liquidités [...].

Le cadre de **régulation prudentielle** de la CRE encadre par ailleurs les pratiques de
couverture des fournisseurs (critère en couverture, hypothèse de température normale — voir
[Prévision long terme](../prevision-long-terme/index.md)).
