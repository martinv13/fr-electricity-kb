---
source_id: rte-offres-service/nouveau-mecanisme-capacite
statut: en-vigueur
date_publication: 2026-05-29
remplace: [rte-offres-service/mecanisme-capacite-al-2017-2026]
remplace_par: []
validite: []
---

# Nouveau mécanisme de capacité PL 2026-2036

| Champ | Valeur |
|---|---|
| **Type** | Page web scrappée |
| **Émetteur** | RTE |
| **URL officielle** | [participer-au-nouveau-mecanisme-de-capacite](https://www.services-rte.com/fr/decouvrez-nos-offres-de-service/participer-au-nouveau-mecanisme-de-capacite.html) |
| **Fichier local** | `sources/rte-offres-service/md/participer-au-nouveau-mecanisme-de-capacite.md` |
| **Scraping** | 2026-05-29 |

## Périmètre

Décrit le nouveau mécanisme de capacité français institué par la loi de finances 2025
(art. L.316-1 à L.316-13 du code de l'énergie) et autorisé par la Commission européenne
le 2025-12-22. Opérationnel à partir de novembre 2026 pour les périodes de livraison
(PL) hivernales 2026-2027 à 2035-2036.

## Points clés

### Design centralisé

- **RTE contractualise** directement le volume de capacité nécessaire (en MW) via des
  enchères, pour le compte de la collectivité.
- **Période de livraison (PL)** : hiver (chevauchement deux années civiles), remplace
  l'ancien format annuel.
- **Taxe** : le coût de la contractualisation est répercuté aux contributeurs
  (fournisseurs, autoconsommateurs, GRD pour leurs pertes) proportionnellement à la
  consommation lors des périodes de pointe.

### Acteurs

| Rôle | Description |
|---|---|
| **TPC** (Titulaire de Périmètre de Certification) | Fusion des anciens rôles Titulaire EDC + RPC. Signe un accord de participation avec RTE ; responsable des engagements de disponibilité de son périmètre. |
| **Contributeur** | Fournisseur, autoconsommateur, GRD pour pertes. Soumis à la taxe calculée sur la consommation lors des périodes de tension. |
| **GRD** | Certifie les capacités RPD via GIPSE. |

### Enchères

En **régime nominal** : 2 enchères par PL.

- **Enchère 1** (principale, ~4 ans avant PL) : contractualiser l'essentiel du volume.
- **Enchère 2** (ajustement, quelques mois avant PL) : réajustement si nécessaire ;
  volume réservé aux flexibilités décarbonées ne pouvant pas se présenter 4 ans avant.

En **régime transitoire** (PL 2026-27 à 2029-30) : enchère unique combinant les deux.

### Signaux PP

Signal PP **unique** pour le contrôle des engagements de disponibilité et le calcul
de la taxe. Remplace les anciens PP1 (obligation des AO) et PP2 (contrôle des exploitants).

### Certification

Toute capacité souhaitant se présenter aux enchères doit être **certifiée préalablement**.
Dépôt de la demande de certification via **GIPSE** pendant le guichet de certification
défini avant chaque enchère.

Possibilité de mandater un autre acteur pour la certification (mandat de délégation).

### Cadre réglementaire

- Loi n° 2025-127 du 2025-02-14 de finances pour 2025 (art. L.316-1 et s.).
- Décret n° 2025-1441 du 2025-12-31.
- Approbation Commission européenne : 2025-12-22 (SA_117564).
- Arts. L.322-5 à L.322-21 du code des impositions : taxe de répartition.

### Contrats ouverts à la signature

- Formulaire d'accord de participation TPC (à envoyer à <rte-mecanismecapacite@rte-france.com>).
- Formulaires contributeur : identification, déclaration périmètre, accords de rattachement.

### Applications SI

| Application | Rôle |
|---|---|
| **GIPSE** | Certification des capacités (RPD) |
| **RMC** | Dépôt et téléchargement des données |
| **API signaux PP** | Signaux PP (version de travail du guide disponible) |

## Articles de la KB associés

- [Mécanisme de capacité AL 2017-2026](mecanisme-capacite-al-2017-2026.md)
- [Valoriser vos flexibilités](valorisez-vos-flexibilites.md)
- [Fourniture — Obligations réglementaires](../../fourniture/obligations/index.md)

## Notes de mise à jour

| Date | Version | Changement détecté |
|---|---|---|
| 2026-05-29 | Scraping initial | Règles publiées ; accord TPC ouvert à signature ; concertation en cours |
