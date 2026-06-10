---
source_id: rte-offres-service/interruptibilite
statut: en-vigueur
date_publication: 2026-05-29
remplace: []
remplace_par: []
validite: []
---

# Appel d'offres interruptibilité

| Champ | Valeur |
|---|---|
| **Type** | Page web scrappée |
| **Émetteur** | RTE |
| **URL officielle** | [l-appel-d-offres-interruptibilite](https://www.services-rte.com/fr/decouvrez-nos-offres-de-services/l-appel-d-offres-interruptibilite.html) |
| **Fichier local** | `sources/rte-offres-service/md/l-appel-d-offres-interruptibilite.md` |
| **Scraping** | 2026-05-29 |

## Périmètre

L'interruptibilité est le 5e type d'action du Plan de Défense du RPT, permettant
l'interruption de grands consommateurs industriels en moins de 5 secondes avant
l'activation du délestage automatique. AO annuel pour une durée d'un an.

## Points clés

### Rôle

- Gestion des situations critiques d'exploitation du système électrique.
- Deux modes d'activation :
  - **Simultané** (automate) sur critère équilibre offre-demande.
  - **Manuel** (dispatching) site à site selon les besoins locaux.
- Capacité interruptible cumulée plafonnée à **1 200 MW**.

### Éligibilité

- Agrégat d'un ou plusieurs sites raccordés RPT ou RPD.
- **Puissance souscrite > 10 MW**.
- Processus permettant l'interruption en **moins de 5 secondes** (passage sous une puissance plafond).

### Agrément technique (prérequis)

Conditions cumulatives :

1. Caractéristiques techniques conformes (niveau de puissance, délais d'interruption).
2. Matériels dédiés (liens télécom avec RTE).
3. Test d'interruption réel réussi.

Reconduction automatique si le contrat précédent était en vigueur, sans activation
défaillante non suivie d'un test conforme.

### AO 2026 (résultat)

- Période : 2025-10-28 au 2025-11-21.
- **16 sites HTB retenus** pour **1 135 MW** contractualisés.

### Formule de suivi de disponibilité

PIC.Indispo(J)ᵢ = min [ max( PIC + P.Plaf – P30M(J)ᵢ ; 0 ) ; PIC ]

Avec :

- PIC = Puissance Interruptible Contractuelle.
- P.Plaf = Puissance Plafond.
- P30M = puissance moyenne consommée au pas demi-horaire i.

Suivi via l'API **Big Physical** (Portail Data).

### Candidature

Plateforme BravoSolution : rte-france.bravosolution.com.

## Articles de la KB associés

- [Valoriser vos flexibilités](valorisez-vos-flexibilites.md)
- [Soutien flexibilités décarbonées](soutien-flexibilites-decarbonees.md)

## Notes de mise à jour

| Date | Version | Changement détecté |
|---|---|---|
| 2026-05-29 | Scraping initial | AO 2026 : 16 sites, 1 135 MW |
