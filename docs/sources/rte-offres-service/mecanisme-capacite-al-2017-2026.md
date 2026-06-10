---
source_id: rte-offres-service/mecanisme-capacite-al-2017-2026
statut: obsolete
date_publication: 2026-05-29
remplace: []
remplace_par: [rte-offres-service/nouveau-mecanisme-capacite]
validite: []
# Mécanisme historique : fonctionnement opérationnel terminé fin 2025, clôture comptable
# (NCE définitifs AL 2025-2026) prévue en 2028. Remplacé par le nouveau mécanisme PL 2026-2036.
---

# Mécanisme de capacité AL 2017-2026

| Champ | Valeur |
|---|---|
| **Type** | Page web scrappée |
| **Émetteur** | RTE |
| **URL officielle** | [mecanisme-de-capacite-AL-2017-2026](https://www.services-rte.com/fr/decouvrez-nos-offres-de-services/mecanisme-de-capacite-AL-2017-2026.html) |
| **Fichier local** | `sources/rte-offres-service/md/mecanisme-de-capacite-AL-2017-2026.md` |
| **Scraping** | 2026-05-29 |

## Périmètre

Décrit le mécanisme de capacité historique français (années de livraison 2017 à 2026),
visant à assurer la sécurité d'approvisionnement lors des pointes hivernales. Fonctionnement
opérationnel terminé fin 2025 ; clôture comptable (calcul des NCE définitifs pour AL 2025-2026)
prévue en 2028.

## Points clés

### Principes

Deux flux parallèles :

1. **Exploitants de capacité** → certifient leur disponibilité → reçoivent des **Garanties
   de Capacité (GC)** → les vendent aux acteurs obligés.
2. **Acteurs obligés** (fournisseurs, GRD pour leurs pertes, autoconsommateurs) → acquièrent
   des GC pour couvrir la consommation de leur portefeuille lors des pointes.

Les GC s'échangent de gré-à-gré ou lors des sessions EPEX.

### Calendrier d'une année de livraison (AL)

- **AL-4** : obligation de certification des capacités de production déjà en service.
- **AL-1 (avant 31/10)** : date limite de certification pour les effacements.
- **Pendant AL** : 15 jours PP1 signalés (7h-15h et 18h-20h, période hiver) ;
  15 à 25 jours PP2 signalés.
- **AL+3** : contrôles RTE :
  - Acteurs obligés : vérification des GC détenues vs. consommations réalisées → règlement financier.
  - Exploitants : calcul du NCE (Niveau de Capacité Effectif) vs. NCC → règlement financier.

### Acteurs et rôles

| Acteur | Rôle |
|---|---|
| **Exploitant de capacité** | Dispose des sites de production/effacement |
| **Titulaire EDC** | Contractualise la certification avec RTE (peut être l'exploitant ou un mandataire) |
| **RPC** | Responsable de Périmètre de Certification — porte financièrement les écarts NCC/NCE |
| **Acteur obligé** | Fournisseur ou consommateur direct ; acquiert les GC |

L'agrégation est obligatoire pour les sites < 1 MW.

### Limites d'émission CO2 (à partir AL 2025)

Contrats signés après le 2019-07-04 : limite ≤ 550 g CO2/kWh OU ≤ 350 kg CO2/an/kWe.
ENR, stockage et effacement sans combustibles fossiles : exemptés de justifier.

### Frais

| Acteur | Frais |
|---|---|
| Acteur obligé (RPT) | 4 €/MW de puissance de référence/an |
| Acteur obligé (RPD via GRD) | 7 €/MW de puissance de référence/an |
| Titulaire EDC (RPT) | 10 €/MW |
| Titulaire EDC (RPD via GRD) | 57 €/MW |
| Compte registre GC | 500 €/compte/an + frais variables (0,40 €/GC échangée en 2026) |

### Applications SI

| Application | Rôle |
|---|---|
| **EPC** (Espace Personnalisé Client) | Certifications, gestion périmètres RPC et AO |
| **REGA** (registre.rega-rte.fr) | Transactions et transferts de GC (compte confidentiel) |
| **ODEON** | Estimation de l'obligation de capacité |
| **RMC** | Déclarations puissances de référence (GRD, AO) |

### Appel d'offres long terme (AOLT) pour nouvelles capacités

AO annuel si bénéfice identifié, 4 ans avant AL. Contrats pour différence sur 7 ans
(prix garanti). Lauréats existants : contrats AOLT adaptés au nouveau mécanisme.

## Articles de la KB associés

- [Nouveau mécanisme de capacité](nouveau-mecanisme-capacite.md)
- [Valoriser vos flexibilités](valorisez-vos-flexibilites.md)
- [Fourniture — Obligations réglementaires](../../fourniture/obligations/index.md)

## Notes de mise à jour

| Date | Version | Changement détecté |
|---|---|---|
| 2026-05-29 | Scraping initial | Mécanisme fermé aux nouvelles demandes ; clôture comptable AL 2025-2026 prévue 2028 |
