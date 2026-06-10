---
source_id: rte-offres-service/mecanisme-ajustement
statut: en-vigueur
date_publication: 2026-05-29
remplace: []
remplace_par: []
validite: []
---

# Participer au mécanisme d'ajustement

| Champ | Valeur |
|---|---|
| **Type** | Page web scrappée |
| **Émetteur** | RTE |
| **URL officielle** | [participer-au-mecanisme-d-ajustement](https://www.services-rte.com/fr/decouvrez-nos-offres-de-services/participer-au-mecanisme-d-ajustement.html) |
| **Fichier local** | `sources/rte-offres-service/md/participer-au-mecanisme-d-ajustement.md` |
| **Scraping** | 2026-05-29 |

## Périmètre

Décrit la qualité d'Acteur d'Ajustement (EDA = Entité d'Ajustement). Tout acteur
disposant de flexibilités (production, consommation, stockage) peut participer au
mécanisme d'ajustement pour les valoriser et contribuer à l'équilibre du système.

## Points clés

### Rôle du mécanisme d'ajustement

Le MA est la **réserve tertiaire manuelle** de RTE. Il permet :

- d'assurer l'équilibre production-consommation en temps réel,
- de contribuer à la résolution des congestions réseau,
- de reconstituer les marges et les services système fréquence.

Chaîne des réserves (par ordre de mobilisation) :

1. Réserve primaire (FCR) — activation automatique.
2. Réserve secondaire (aFRR) — activation automatique.
3. Réserve tertiaire (MA) — activation manuelle.

### Offres d'ajustement

Une offre est définie par un **sens** (hausse = augmentation production / baisse conso ;
baisse = réduction production / augmentation conso), un **prix** et des **Conditions
d'Utilisation de l'Offre (CUO)**.

Deux types d'offres :

- **Standards** : respectent un gabarit prédéfini pour partage sur les plateformes
  européennes MARI (mFRR) et TERRE/PICASSO.
- **Spécifiques** : destinées exclusivement au marché français, caractéristiques libres.

Valorisation :

- Offres standards → prix marginal.
- Offres spécifiques → prix de l'offre.

### Processus de qualification EDA (6 étapes)

1. Compléter l'annexe 2.A1 (demande d'acquisition qualité EDA et/ou RP) et envoyer
   à <marketservices@rte-france.com>.
2. Obtenir un code EIC si non encore disponible.
3. Envoyer les documents listés dans l'annexe 2.A1.
4. Fournir la liste des éléments pour l'accord de participation AA/RP.
5. Déclarer les éléments constitutifs du périmètre d'ajustement.
6. Réaliser les **tests SI de pré-qualification** (obligatoires).

> Les installations raccordées au RPT ont **l'obligation** d'offrir leur puissance
> disponible sur le MA.

### Applications SI utilisées

| Application | Rôle |
|---|---|
| **GIPSE** | Déclarer/modifier les EDA et leurs périmètres |
| **TOPASE** | Envoyer les programmes d'appel et offres standards |
| **TOTEM** | Envoyer les offres standards mFRR vers MARI |
| **TAO** | Recevoir les ordres d'ajustement de RTE |
| **BOB** | Récupérer les données de valorisation |

### Évolutions réglementaires prévues (dates pivot)

- **MA5** (notifié 2026-01-28) : passage à 96 guichets d'offres IJ.
- **MA10** (T3 2026) : suppression du cadre dérogatoire des offres < 10 MW.
- **MA11** (T1 2026) : participation MARI en Scheduled Activation.
- **MA2** (T3 2026) : obligation PA pour EDA Injection RPD.
- **MA13** (T2 2026) : passage des CUO au pas 15 min.

### Documentation de référence

- RM 2 — Mécanisme d'Ajustement (V02 — 2026-01-01)
- Guide d'implémentation TOPASE V2.2
- Documentation TAO (05-2026)
- Documentation BOB (API externe)
- Règles d'agrégation des EDP multisites

## Articles de la KB associés

- [Agrégation — Processus](../../agregation/processus/index.md)
- [Source RM 2](../rte-regles-marche.md#rm-2--mécanisme-dajustement)

## Notes de mise à jour

| Date | Version | Changement détecté |
|---|---|---|
| 2026-05-29 | Scraping initial | RM 2 V02 en vigueur depuis 2026-01-01 |
