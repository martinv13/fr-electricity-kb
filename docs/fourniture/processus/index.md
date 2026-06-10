# Processus — Fourniture

Processus opérationnels d'un fournisseur d'électricité HTA-BT qui assure également
le rôle de **Responsable d'Équilibre (RE)** — ce dernier pouvant être sous-traité.
Cette page donne la **vue d'ensemble** ; chaque sous-processus est détaillé dans sa
propre page avec le diagramme le plus adapté (séquence, flux de données, logigramme).

---

## Acteurs externes

| Acteur | Rôle dans les processus |
|---|---|
| **Client** | Demande d'offre (AO / devis), signature, consommation, paiement |
| **Enedis (GRD) / SGE** | Entrées-sorties de PDL, données de comptage, facture TURPE |
| **RTE** | Gestion du périmètre d'équilibre, règlement des écarts |
| **Marchés de gros** | Bourse (EEX/EPEX) et gré à gré (OTC) : achats à terme, J-1, intraday |
| **État / CRE & registres** | Obligations (CEE, garanties de capacité), taxes, registres (GO, capacité) |

---

## Vue d'ensemble

Cartographie des sous-processus (rectangles) et des flux d'information principaux
échangés avec les acteurs externes (extrémités). Les boucles internes relient le
pilotage à la construction du prix.

```mermaid
flowchart TD
  CLIENT([Client])
  ENEDIS([Enedis / GRD · SGE])
  RTE([RTE])
  MARCHE([Marchés de gros<br/>Bourse + OTC])
  ETAT([État / CRE<br/>& registres])

  subgraph FRN[Fournisseur-RE]
    DC[Développement commercial<br/>& contractualisation]
    PX[Construction du prix]
    PLT[Prévision long terme]
    COUV[Couverture / appro.]
    GP[Gestion de périmètre]
    PJ1[Prévision J-1]
    EQ[Équilibrage J-1]
    FACT[Facturation & encaissement]
    RF[Risques financiers]
    PIL[Pilotage & marge]
  end

  CLIENT -- "AO / demande de devis" --> DC
  DC -- "paramètres de l'offre" --> PX
  PLT -- "conso prév. par scénario" --> PX
  PLT -- "volumes à couvrir" --> COUV
  PX -- "offre / contrat" --> CLIENT
  CLIENT -- "mandat / liste PDL" --> GP
  GP <-->|"flux SGE : MES, résiliation, CMDPS"| ENEDIS
  COUV <-->|"ordres à terme / OTC"| MARCHE
  COUV -- "déclarations d'échanges de blocs" --> RTE
  PJ1 -- "conso prév. 15 min" --> EQ
  EQ <-->|"enchères J-1 / intraday"| MARCHE
  MARCHE -- "programmes par RE" --> RTE
  ENEDIS -- "soutirages réels" --> RTE
  RTE -- "facture d'écarts" --> EQ
  ENEDIS -- "comptage + facture TURPE" --> FACT
  FACT -- "facture" --> CLIENT
  CLIENT -- "paiement" --> FACT
  FACT -- "impayés" --> RF
  COUV -- "appels de marge / collatéral" --> RF
  ETAT -- "obligations CEE/capacité · taxes" --> COUV
  FACT -- "coûts réalisés" --> PIL
  EQ -- "coûts d'écarts" --> PIL
  DC -- "AO perdus / gagnés" --> PIL
  PIL -- "évolution des méthodes" --> PX
```

*Cartographie de synthèse : chaque flux est détaillé et sourcé dans la page du sous-processus
correspondant.*

---

## Découpage en sous-processus

Les sous-processus sont regroupés en trois familles : la **chaîne commerciale**
(de l'appel d'offres à la facture), l'**approvisionnement et l'équilibrage**
(rôle RE), et les processus **transverses** (risques, pilotage).

### Chaîne commerciale

- [Développement commercial & contractualisation](developpement-commercial/index.md) :
  réponse aux AO et aux demandes de devis, élaboration de l'offre, signature et onboarding.
- [Pricing](pricing/index.md) : construction du prix par agrégation des briques de coûts,
  primes de risque, part fixe.
- [Gestion de périmètre](gestion-perimetre/index.md) : entrées/sorties de PDL,
  changement de fournisseur, clients multi-sites, échanges SGE.
- [Facturation](facturation/index.md) : cycle de facturation, ajustements, encaissement.

### Approvisionnement & équilibrage (rôle RE)

- [Prévision long terme](prevision-long-terme/index.md) : consommation prévisionnelle par
  client et par offre, pour la tarification et la couverture.
- [Couverture](couverture/index.md) : approvisionnement en gros, couverture du portefeuille,
  déclarations d'échanges de blocs à RTE, mécanisme de capacité.
- [Prévision J-1](prevision-da/index.md) : consommation prévisionnelle à maille 15 min
  pour la journée du lendemain.
- [Équilibrage J-1](equilibrage-da/index.md) : approvisionnement de la position résiduelle
  sur les marchés J-1/intraday, règlement des écarts.

### Transverses

- [Risques financiers](risques-financiers/index.md) : risque crédit client
  (impayés, cautions) et risque de marché/contrepartie (collatéral, appels de marge).
- [Pilotage & marge](pilotage-marge/index.md) : suivi des coûts et de l'activité
  commerciale, boucle d'amélioration des méthodes d'élaboration des offres.
