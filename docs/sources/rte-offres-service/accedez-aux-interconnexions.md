---
source_id: rte-offres-service/accedez-aux-interconnexions
statut: en-vigueur
date_publication: 2026-05-29
remplace: []
remplace_par: []
validite: []
---

# Accéder aux interconnexions françaises

| Champ | Valeur |
|---|---|
| **Type** | Page web scrappée |
| **Émetteur** | RTE |
| **URL officielle** | [accedez-aux-interconnexions](https://www.services-rte.com/fr/decouvrez-nos-offres-de-services/accedez-aux-interconnexions.html) |
| **Fichier local** | `sources/rte-offres-service/md/accedez-aux-interconnexions.md` |
| **Scraping** | 2026-05-29 |

## Périmètre

Modalités d'accès aux 6 interconnexions françaises pour les acteurs souhaitant
importer ou exporter de l'énergie. Décrit les méthodes d'allocation de capacité,
les prérequis contractuels et les applications SI.

## Points clés

### Les 6 frontières françaises

| Frontière | Partenaire GRT | Acronyme |
|---|---|---|
| France — Grande-Bretagne | National Grid | IFA, IFA2, ElecLink |
| France — Belgique | Elia | IFB |
| France — Allemagne | Amprion / TransnetBW | IFD |
| France — Italie | Terna | IFI |
| France — Espagne | REE | IFE |
| France — Suisse | Swissgrid | IFS |

### Méthodes d'allocation de capacité

**Allocation implicite** : capacité acquise automatiquement lors de l'achat/vente
d'énergie sur les bourses (EPEX, NordPool) via le couplage de marché.

- Journalière (SDAC) : toutes frontières sauf GB et CH.
- Infrajournalière (SIDC continu + enchères) : BE/DE/IT/ES.

**Allocation explicite** : enchères organisées par le bureau JAO, puis nomination
des programmes d'échange auprès des GRT.

- Long terme (annuel, mensuel) : toutes frontières.
- Journalière : GB (IFA/IFA2/ElecLink), CH.
- Infrajournalière continue : CH (plateforme ICS), DE (XBID CMM), GB (enchères explicites).

### Tableau de synthèse par frontière

| Frontière | LT | J-1 | IJ |
|---|---|---|---|
| GB | Explicite | Explicite | Explicite |
| BE | Explicite | Implicite (couplage) | Implicite |
| DE | Explicite | Implicite (couplage) | Implicite + Explicite (XBID) |
| IT | Explicite | Implicite (couplage) | Implicite |
| ES | Explicite | Implicite (couplage) | Implicite |
| CH | Explicite (FR→CH annuel/mensuel ; CH→FR mensuel mai-sept) | Explicite | Explicite continue (ICS) |

### Prérequis contractuels

1. Être RE ou rattacher les transactions à un périmètre RE.
2. Disposer des autorisations légales de commerce d'énergie dans un État EEE.
3. Adhérer au **RM Chapitre 6** (Import-Export) pour la nomination à RTE.
4. Adhérer aux règles d'allocation de la frontière concernée : accord JAO, Règles IFD/IFS/IFA.

### Frais

**77 €/mois** par transaction (par frontière et par échéance, pour le mois M-1).

### Applications SI

| Application | Rôle |
|---|---|
| **JAO** | Enchères explicites long terme, J-1, IJ (toutes frontières sauf IFA via RNP) |
| **OCAPPI** | Nominations des droits explicites (frontières hors FR-GB) |
| **ICS** | Allocation explicite continue IJ France-Suisse |
| **RNP** | Nominations IFA1, IFA2 et autres |

### Use-it-or-Sell-it

En allocation explicite, si la capacité acquise n'est pas utilisée, possibilité de :

- Transférer à un autre participant.
- Revendre à l'enchère suivante.
- Bénéficier du principe UIOSI (rémunération automatique du volume non nominé).

### Documentation de référence

- RM 6 — Import-Export (V01 — 2024-12-01)
- Règlements CACM, FCA, SOGL (UE 2017/1485)

## Articles de la KB associés

- [Agrégation — Processus](../../agregation/processus/index.md)
- [Source RM 6](../rte-regles-marche.md#rm-6--importations-et-exportations)

## Notes de mise à jour

| Date | Version | Changement détecté |
|---|---|---|
| 2026-05-29 | Scraping initial | — |
