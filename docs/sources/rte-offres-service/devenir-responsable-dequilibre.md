---
source_id: rte-offres-service/devenir-responsable-dequilibre
statut: en-vigueur
date_publication: 2026-05-29
remplace: []
remplace_par: []
validite: []
---

# Devenir responsable d'équilibre

| Champ | Valeur |
|---|---|
| **Type** | Page web scrappée |
| **Émetteur** | RTE |
| **URL officielle** | [devenir-responsable-dequilibre](https://www.services-rte.com/fr/decouvrez-nos-offres-de-services/devenir-responsable-dequilibre.html) |
| **Fichier local** | `sources/rte-offres-service/md/devenir-responsable-dequilibre.md` |
| **Scraping** | 2026-05-29 |

## Périmètre

Décrit la qualité de Responsable d'Équilibre (RE) : rôle contractuel, processus
d'acquisition, services associés et frais. Tout acteur souhaitant produire, consommer,
vendre, acheter, importer ou exporter de l'électricité sur le marché français doit
être RE ou désigner un RE.

## Points clés

### Rôle et responsabilités

- **Avant le temps réel** : le RE s'assure de l'adéquation injections/soutirages dans
  son périmètre d'équilibre. Les écarts constatés a posteriori sont facturés au PRE.
- **En temps réel** : RTE assure l'équilibre physique ; le coût des ajustements activés
  est répercuté sur les RE en écart.
- Le RE peut modifier les volumes de son périmètre via des **échanges de blocs (PEB)**
  jusqu'à l'heure limite d'accès réseau.

### Reconstitution des flux

Le calcul des écarts repose sur deux types de données :

- **Déclaratives** : PEB, transactions import/export, achats/ventes sur bourses.
- **Physiques** : données de comptage des sites de production/consommation transmises
  par RTE (RPT) et les GRD (RPD).

Les écarts sont calculés **mensuellement** au pas 30 min et facturés au PRE.

### Processus de contractualisation (9 étapes)

1. Compléter le KYC en ligne (annexe 3.A2) pour vérification de fiabilité.
2. Obtenir un code EIC type X si nécessaire (formulaire en ligne BLC).
3. Compléter et signer la demande d'acquisition de qualité RE (annexe 3.A1).
4. Envoyer les documents listés dans l'annexe 3.A1.
5. Fournir les éléments pour l'accord de participation (annexe 3.A3).
6. Établir une **garantie bancaire** conforme au modèle (annexe 0.A4) au montant
   minimal du tableau 3.0.1.
7. Signer un contrat avec chaque GRD ayant des actifs dans le périmètre.
8. Déclarer les éléments RPT constitutifs du périmètre (annexe 3.A5).
9. Déclarer les éléments RPD auprès de chaque GRD (annexes 3.AA).

Pour **désigner un RE tiers**, renseigner uniquement l'annexe 3.A5.

### Services disponibles en tant que RE

- Données publiques et privées sur le Portail Services et Portail Data (API).
- Service **PEB** (Programmation des Échanges de Blocs) pour achats/ventes de gré-à-gré.
- Accès via certificat PKI.

### Frais de gestion RE

- **77 €/mois** par transaction d'import ou d'export (par frontière et échéance, du mois M-1).
- **7,50 €** par PEB validé (par contrepartie, par sens, par journée J).
- Coefficient "c" (soutirage physique) = 0 €/MWh depuis le 1er février 2017.

### Documentation de référence

- RM 0 — Dispositions générales (garantie bancaire, KYC)
- RM 3 — Dispositif de responsable d'équilibre (chapitre complet)

## Articles de la KB associés

- [Agrégation — Processus](../../agregation/processus/index.md)
- [Référentiel — Entités](../../referentiel/entites/index.md)
- [Source RM 3](../rte-regles-marche.md#rm-3--dispositif-de-responsable-déquilibre)

## Notes de mise à jour

| Date | Version | Changement détecté |
|---|---|---|
| 2026-05-29 | Scraping initial | — |
