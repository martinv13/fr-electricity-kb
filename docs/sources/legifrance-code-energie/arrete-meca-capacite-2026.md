---
source_id: legifrance-code-energie/arrete-meca-capacite-2026
statut: en-vigueur
date_publication: 2026-03-22
remplace: []
remplace_par: []
validite: []
# Entre en vigueur par décret, au plus tard le 22 juin 2026 (art. 2).
---

# Arrêté du 18 mars 2026 — Règles du mécanisme de capacité

| Champ | Valeur |
|---|---|
| **Type** | Arrêté ministériel + annexe (règles opérationnelles RTE) |
| **Émetteur** | Ministère de l'Économie / Direction de l'énergie (L. KUENY) |
| **NOR** | ECOR2603071A |
| **Publication JO** | 22 mars 2026, n°0070, texte n°12 |
| **Fichier local** | `sources/legifrance-code-energie/md/arrete-meca-capacite-2026.md` |
| **Fichier PDF** | `sources/legifrance-code-energie/pdf/joe_20260322_0070_0012.pdf` |
| **Entrée en vigueur** | Par décret, au plus tard le 22 juin 2026 |
| **Cadence de mise à jour** | À chaque arrêté modificatif (ponctuelle) |

## Périmètre

Règles de fonctionnement du mécanisme de capacité français institué par la loi de
finances 2025 (art. L.316-1 et s. du code de l'énergie), approuvé par la Commission
européenne le 22 décembre 2025 (décision SA.117564).

Corpus réglementaire complet : loi n° 2025-127 du 14 février 2025 (art. 19) →
décret n° 2025-1441 du 31 décembre 2025 → **présent arrêté** (règles opérationnelles).

Supersède les règles de l'ancien mécanisme de capacité (arrêté du 5 octobre 2023,
régime AL 2017-2026).

## Points clés

### Architecture du mécanisme

???+ quote "Source — legifrance-code-energie/arrete-meca-capacite-2026 · A.2 Préambule"
    > Il repose sur une acquisition directe, par le gestionnaire du réseau public de
    > transport, des capacités correspondant aux besoins du système électrique, auprès
    > des Exploitants de Capacités de Production et de Stockage et d'effacement de
    > consommation.

- **RTE contractualise directement** les capacités via enchères (remplace les obligations
  d'achat de l'ancien régime).
- **Période de Livraison (PL)** : 5 mois (1er novembre N-1 → 31 mars N), remplace
  l'ancienne Année de Livraison (AL) annuelle.
- **Période de Pointe (PP)** : signal unique pour contrôle de disponibilité et calcul de
  la Quote-Part (remplace PP1 + PP2 de l'ancien mécanisme).

### Acteurs

| Rôle | Définition dans les Règles |
|---|---|
| **TPC** — Titulaire de Périmètre de Certification | Exploitant de capacité signataire d'un Accord de Participation avec RTE ; responsable des engagements de disponibilité et des pénalités d'écart. |
| **Contributeur** | Fournisseur (L.333-1) ou consommateur auto-alimenté ; soumis à la Quote-Part de Contribution calculée sur la consommation pendant les PP. |
| **GRD** | Certifie les capacités RPD via GIPSE ; transmet les Puissances de Référence à RTE. |
| **EDC** — Entité de Certification | Unité élémentaire de certification (regroupement de sites) par PL. |

### Enchères

En **régime nominal** (PL 2030-31 et au-delà) : 2 enchères par PL.

???+ quote "Source — legifrance-code-energie/arrete-meca-capacite-2026 · F.2 Enchères"
    > Enchère 1 (principale, ~4 ans avant PL) : contractualiser l'essentiel du volume.
    > Enchère 2 (ajustement) : volume réservé aux flexibilités décarbonées ne pouvant pas
    > se présenter 4 ans avant.

En **régime transitoire** (PL 2026-27 à 2029-30) : enchère unique combinant les deux.

Volume réservé aux flexibilités décarbonées : filières batterie, effacement, hydraulique
pompage-turbinage.

### Certification

- Obligation de certification pour tout exploitant raccordé au RPT ou RPD en métropole
  continentale (art. L.316-8 code de l'énergie).
- **Méthode Standard** : certification via contrôle de réalisation sur PP (Courbe de
  Charge télérelevée ou activations).
- **Méthode Normative** : dérogatoire, pour les EDC à production fatale ; certification
  basée sur Coefficient d'Observabilité.
- **Contractualisation pluriannuelle** disponible pour les nouvelles capacités (art. L.316-6).

### Règlement financier

- **TPC** : reçoit la rémunération du contrat ; paie des pénalités si Volume Disponible <
  Volume Contractualisé (Prix de Référence de la Pénalisation des Écarts, PRPE).
- **Contributeur** : paie la Quote-Part de Contribution = Quotient × Puissance de
  Référence du périmètre pendant les PP ; régularisation après PL.

## Structure du document (205 pages)

| Section | Contenu |
|---|---|
| A | Définitions (~60 termes) + Préambule |
| B | Dispositions générales (cadre juridique, entrée en vigueur, force majeure) |
| C | Paramètres (PL, PP, température extrême, paramètres économiques/techniques) |
| D | Participation : Contributeurs + TPC (déclarations, périmètres, accords) |
| E | Certification (guichet, EDC, méthodes Standard/Normative, Volume Certifié) |
| F | Contractualisation (enchères, marché secondaire) |
| G | Contrôle de la disponibilité (Méthode Standard et Normative) |
| H | Règlement financier TPC (rémunération, pénalités, frais de gestion) |
| I | Calcul de la Quote-Part de Contribution (coût méca., Puissances de Référence) |
| J | Facturation et paiement (TPC + Contributeurs) |
| K | Indicateurs et publications |
| L | Modalités relatives aux GRD |

## Articles de la KB associés

- [Nouveau mécanisme de capacité PL 2026-2036](../rte-offres-service/nouveau-mecanisme-capacite.md)
- [Mécanisme de capacité AL 2017-2026](../rte-offres-service/mecanisme-capacite-al-2017-2026.md)
- [Fourniture — Obligations réglementaires](../../fourniture/obligations/index.md)

## Notes de mise à jour

| Date | Version | Changement détecté |
|---|---|---|
| 2026-06-09 | Ingestion initiale | Arrêté du 18 mars 2026 publié au JO du 22 mars 2026 |
