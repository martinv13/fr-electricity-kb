---
source_id: rte-offres-service/programmer-puissances-actives
statut: en-vigueur
date_publication: 2026-05-29
remplace: []
remplace_par: []
validite: []
---

# Programmer vos puissances actives

| Champ | Valeur |
|---|---|
| **Type** | Page web scrappée |
| **Émetteur** | RTE |
| **URL officielle** | [programmer-vos-puissances-actives](https://www.services-rte.com/fr/decouvrez-nos-offres-de-services/programmer-vos-puissances-actives.html) |
| **Fichier local** | `sources/rte-offres-service/md/programmer-vos-puissances-actives.md` |
| **Scraping** | 2026-05-29 |

## Périmètre

Décrit le dispositif de programmation et la qualité de Responsable de Programmation (RP).
Obligatoire pour toute installation raccordée au RPT et pour les installations RPD non
marginales.

## Points clés

### Principe

Les acteurs doivent transmettre chaque jour pour J :

- **Programmes d'appel** (RP) : chronique de puissance active + contraintes techniques.
- **Programmation en services système fréquence** (Responsables de Réserve) : réserves
  primaire et secondaire.
- **Offres d'ajustement** (EDA) : soumises avant J-1 16h30, réactualisables à chaque
  guichet IJ.

La programmation permet à RTE de connaître ses marges disponibles et d'anticiper les
contraintes réseau.

### Format du programme d'appel

Quintuplet au pas 30', 15' ou 5' pour une journée J :

1. Chronique de puissance active.
2. Chronique de réserve primaire à la hausse.
3. Chronique de réserve primaire à la baisse.
4. Chronique de réserve secondaire à la hausse.
5. Chronique de réserve secondaire à la baisse.

### Calendrier et transmissions

- Ouverture possible dès **J-7**.
- Première version attendue au plus tard à **J-1 12h30**.
- Réactualisation possible jusqu'à **J 22h** à chaque guichet horaire.
- Déclaration préalable de la résolution (30'/15'/5') dans **GIPSE**.
- Transmission des programmes via **TOPASE** (certificat PKI requis).

### Processus de contractualisation (4 étapes)

1. Compléter et retourner le formulaire de demande RP (annexe 1.A1 des RM Chapitre 1).
2. Fournir les éléments pour l'accord de participation AA/RP.
3. Déclarer les éléments constitutifs du périmètre de programmation (annexe 1.A3).
4. Réaliser les tests SI préalables.

### Applications SI utilisées

| Application | Rôle |
|---|---|
| **GIPSE** | Déclaration et gestion des EDP (Entités de Programmation) |
| **TOPASE** | Envoi des programmes d'appel et des offres d'ajustement standards |

### Documentation de référence

- RM 1 — Dispositif de Programmation (V02 — 2026-01-01)
- Guide d'implémentation TOPASE V2.2

## Articles de la KB associés

- [Agrégation — Processus](../../agregation/processus/index.md)
- [Source RM 1](../rte-regles-marche.md#rm-1--dispositif-de-programmation)

## Notes de mise à jour

| Date | Version | Changement détecté |
|---|---|---|
| 2026-05-29 | Scraping initial | RM 1 V02 en vigueur depuis 2026-01-01 |
