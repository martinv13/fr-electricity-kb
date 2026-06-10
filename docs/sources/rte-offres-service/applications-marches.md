---
source_id: rte-offres-service/applications-marches
statut: en-vigueur
date_publication: 2026-05-29
remplace: []
remplace_par: []
validite: []
---

# Applications marchés RTE

| Champ | Valeur |
|---|---|
| **Type** | Page web scrappée |
| **Émetteur** | RTE |
| **URL officielle** | [applications-marches](https://www.services-rte.com/fr/decouvrez-nos-offres-de-services/applications-marches.html) |
| **Fichier local** | `sources/rte-offres-service/md/applications-marches.md` |
| **Scraping** | 2026-05-29 |

## Périmètre

Catalogue de toutes les applications SI de RTE permettant aux acteurs de marché d'accéder
aux mécanismes. Prérequis commun : certificat PKI RTE.

## Catalogue des applications

### Gestion des périmètres

| Application | Acteurs | Rôle |
|---|---|---|
| **GIPSE** | RP, EDA, EDR, OE, EDC, GRD | Constituer/modifier/clôturer les entités de marché (EDP, EDA, EDR, EDE, EDC) ; GRD : déposer FIPS, référentiels sites |
| **PKI** | Tous | Certificat numérique d'accès au SI RTE |
| **BLC (code EIC)** | Tous | Formulaire de demande de code EIC |

### Programmation et ajustement

| Application | Acteurs | Rôle |
|---|---|---|
| **TOPASE** | RP, EDA, EDR | Envoi des programmes d'appel et offres d'ajustement standards (réserve de remplacement) |
| **TOTEM** | RP, EDA | Envoi des offres d'ajustement standards mFRR vers la plateforme européenne MARI |
| **TAO** | EDA (receveurs d'ordres) | Réception des ordres d'ajustement envoyés par RTE |
| **BOB** | EDA | Récupération des données de valorisation des ajustements |
| **PEB** | RE | Déclaration des échanges de blocs d'énergie entre RE et/ou vers un site de soutirage |
| **CRISTAL/NER** | EDA, EDR | Notification des échanges de réserves RR-RC |

### Services système fréquence

| Application | Acteurs | Rôle |
|---|---|---|
| **RACOON** | EDR, EDA | AO journaliers/périodiques pour RR, RC et aFRR (SSYf) |
| **Regelleistung.net** | EDR | AO journaliers FCR (réserve primaire) — transfrontalier |
| **TOPNIVEAU** | EDR | Dépôt des offres d'énergie de réserve secondaire (aFRR) |
| **RMC** | EDR, GRD, OE, AO | Routeur multi-canal : chroniques SSYf, NER, mécanisme de capacité (GRD), NEBCO (GRD, OE) |

### Mécanisme de capacité

| Application | Acteurs | Rôle |
|---|---|---|
| **EPC** | EDC, RPC, AO, GRD | Espace Personnalisé Client : certifications, gestion périmètres RPC et AO |
| **REGA** | EDC, RPC, AO, traders | Registre des Garanties de Capacité (transactions, transferts, compte confidentiel) |
| **ODEON** | AO, consommateurs | Estimation de l'obligation de capacité |
| **RMC** (volet MECAPA) | GRD, AO | Puissances de référence, PEB RE-site pour l'obligation |
| **GIPSE** (volet MECAPA) | GRD | Certification des EDC via GIPSE pour le nouveau mécanisme |

### Interconnexions

| Application | Acteurs | Rôle |
|---|---|---|
| **JAO** | Acteurs interconnexions | Enchères explicites long terme, J-1, IJ pour FR-CH/BE/DE/ES/IT/GB/ElecLink |
| **OCAPPI** | Acteurs interconnexions | Nominations des droits explicites (toutes frontières sauf IFA via RNP) |
| **ICS** | Acteurs interconnexions | Allocation explicite continue IJ France-Suisse |
| **RNP** | Acteurs interconnexions | Nominations IFA1, IFA2 et autres |

### NEBCO

| Application | Acteurs | Rôle |
|---|---|---|
| **API NEBEF v1** | OE | Transmission et consultation des données d'effacement |
| **RMC** (volet NEBCO) | GRD, OE | FIPS, périmètres EDE, courbes de charge, prévisions, listes d'engagement AOFD |

### Autres

| Application | Acteurs | Rôle |
|---|---|---|
| **ECLIPSE** | Fournisseurs de pertes | Achats d'énergie pour compensation des pertes RPT |
| **SFTP** | GRD, EDC | Données de collecte pour certification NCE (mécanisme de capacité) |

## Articles de la KB associés

- [Agrégation — Processus](../../agregation/processus/index.md)

## Notes de mise à jour

| Date | Version | Changement détecté |
|---|---|---|
| 2026-05-29 | Scraping initial | — |
