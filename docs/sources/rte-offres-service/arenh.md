---
source_id: rte-offres-service/arenh
statut: obsolete
date_publication: 2026-05-29
remplace: []
remplace_par: []
validite: []
# Dispositif ARENH terminé le 31/12/2025 ; plus de nouvelles cessions. Page conservée à titre historique.
---

# Dispositif ARENH (terminé)

| Champ | Valeur |
|---|---|
| **Type** | Page web scrappée |
| **Émetteur** | RTE |
| **URL officielle** | [consulter-le-dispositif-arenh](https://www.services-rte.com/fr/decouvrez-nos-offres-de-services/consulter-le-dispositif-arenh.html) |
| **Fichier local** | `sources/rte-offres-service/md/consulter-le-dispositif-arenh.md` |
| **Scraping** | 2026-05-29 |

## Périmètre

L'ARENH (Accès Régulé à l'Électricité Nucléaire Historique) a permis aux fournisseurs
alternatifs d'acheter de l'électricité nucléaire d'EDF à un prix régulé de 2011 à fin 2025.
Le mécanisme est **terminé** mais le fonctionnement opérationnel continue jusqu'au calcul
des compléments de prix pour l'année 2025 (prévu avril 2026).

## Points clés

### Période de validité

- Opérationnel : 2011-07-01 au 2025-12-31.
- Dernières demandes de droits : fin 2024 pour l'année 2025.
- Clôture définitive : calcul des compléments de prix ex post par la CRE (avril 2026).

### Mécanisme

1. Les fournisseurs demandaient leurs droits ARENH à la CRE (sur la base de prévisions
   de consommation).
2. La CRE attribuait et notifiait les droits à EDF, la Caisse des Dépôts et Consignations
   et RTE.
3. **RTE** transférait l'énergie vers les périmètres d'équilibre des RE désignés par
   les fournisseurs bénéficiaires (modalités de transfert confidentielles vis-à-vis d'EDF).
4. Les **flux financiers** étaient gérés par la Caisse des Dépôts et Consignations.

### Mécanisme ex post (complément de prix)

Pour éviter les effets d'aubaine, si un fournisseur n'a pas développé son portefeuille
comme prévu, un **complément de prix** est calculé sur les volumes alloués en excès.
Ce calcul est réalisé ex post par la CRE sur la base des consommations constatées
remontées par les gestionnaires de réseau.

### Obligations résiduelles pour les RE multi-fournisseurs

Un RE multi-fournisseurs (périmètre avec clients alimentés par plusieurs fournisseurs
dont au moins un bénéficiaire ARENH) doit calculer les courbes de charges détaillées
par fournisseur et les transmettre à RTE.

### Calcul de la consommation constatée

- Méthode approuvée par la CRE le 2011-12-15.
- Distingue les consommateurs ≤ 36 kVA et > 36 kVA.
- GRD : transmettent les courbes de charges RPD agrégées par RE.
- RTE : agrège RPT + RPD et publie aux RE concernés.
- Transmission à la CRE : au plus tard fin avril de l'année A+1.

## Articles de la KB associés

- [Fourniture — Processus marché](../../fourniture/processus/couverture/index.md)
- [Référentiel — Entités](../../referentiel/entites/index.md)

## Notes de mise à jour

| Date | Version | Changement détecté |
|---|---|---|
| 2026-05-29 | Scraping initial | Mécanisme terminé fin 2025 ; clôture comptable avril 2026 |
