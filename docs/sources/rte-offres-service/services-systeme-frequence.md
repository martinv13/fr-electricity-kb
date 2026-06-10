---
source_id: rte-offres-service/services-systeme-frequence
statut: en-vigueur
date_publication: 2026-05-29
remplace: []
remplace_par: []
validite: []
---

# Fournir des services système fréquence

| Champ | Valeur |
|---|---|
| **Type** | Page web scrappée |
| **Émetteur** | RTE |
| **URL officielle** | [fournir-des-services-systeme-frequence](https://www.services-rte.com/fr/decouvrez-nos-offres-de-services/fournir-des-services-systeme-frequence.html) |
| **Fichier local** | `sources/rte-offres-service/md/fournir-des-services-systeme-frequence.md` |
| **Scraping** | 2026-05-29 |

## Périmètre

Décrit la qualité de Responsable de Réserve (EDR = Entité de Réserve) pour la fourniture
des services système fréquence : FCR (réserve primaire) et aFRR (réserve secondaire).
Ouvert à toutes les technologies (production, stockage, consommation) raccordées en
France continentale, après certification.

## Points clés

### FCR — Réserve Primaire (Frequency Containment Reserve)

- Activation **automatique** en fonction de l'écart de fréquence (± 50 Hz).
- Contractualisation par **AO transfrontalier J-1** via la plateforme **Regelleistung.net**
  (FCR cooperation ENTSO-E).
- Produits **symétriques** (hausse et baisse), plages de 4h (6 plages journalières).
- Capacité minimale offerte : **1 MW** ; offre indivisible : max **25 MW**.
- Dépôt des offres avant **J-1 8h** ; résultats à 8h30.
- Rémunération : capacité au **prix marginal** de l'AO ; énergie au **prix spot 15 min**.
- Obligation de participation pour les acteurs disposant de capacités certifiées FCR.

### aFRR — Réserve Secondaire (automatic Frequency Restoration Reserve)

- Activation **automatique** sur signal RTE (niveau de téléréglage Ni).
- Contractualisation par **AO national J-1** via la plateforme **RACOON**.
- Produits asymétriques (hausse ou baisse), plages d'1h ou heures consécutives.
- Capacité minimale offerte : **1 MW** ; offre indivisible : max **200 MW** (incrément max 20 MW).
- Dépôt des offres avant **J-1 9h** ; résultats à 9h30.
- Rémunération capacité : prix marginal AO ; énergie : via plateforme **PICASSO** (marché
  de l'énergie aFRR, connecté depuis le 2 avril 2025).
- Obligation de participation pour les acteurs disposant de capacités certifiées aFRR.

### Besoins aFRR en vigueur

Semestre d'été 2026 (à partir du 2026-04-01) :

| Plage | Hausse (MW) | Baisse (MW) |
|---|---|---|
| 0h-4h | 603 | 671 |
| 4h-8h | 586 | 547 |
| 8h-12h | 900 | 869 |
| 12h-16h | 895 | 745 |
| 16h-20h | 1526 | 947 |
| 20h-0h | 698 | 733 |

### Paramètres financiers 2026

- **Prix Forfaitaire de Capacité (PFC) 2026** : 5,625 €/MW par quart-heure.
- **Indemnité SA (déficit SSY dû à un ajustement MA)** :
  - S2025 = 3,76 €/hMW.
  - S2026 = 119,72 €/hMW (hausse liée au solde 2025 négatif).

### Processus de qualification EDR (7 étapes)

1. Compléter le questionnaire KYC (annexe 4.A10).
2. Obtenir un code EIC si nécessaire.
3. Compléter et envoyer l'accord de participation (annexe 4.A1) + interlocuteurs (4.A2).
4. Envoyer les documents listés dans 4.A1.
5. Demander un raccordement au **SI de téléconduite de RTE** (obligatoire).
6. Faire **certifier les capacités** (articles 4.G, annexes 4.A12 et 4.A13).
7. Déclarer les éléments constitutifs du périmètre de réserve (annexe 4.A4 via GIPSE).

> Depuis le pivot SY19 (S1 2026) : participation expérimentale des ENR aux SSYf.

### Applications SI

| Application | Rôle |
|---|---|
| **RACOON** | AO journaliers aFRR et RR-RC |
| **Regelleistung.net** | AO journaliers FCR |
| **TOPNIVEAU** | Dépôt des offres d'énergie aFRR |
| **GIPSE** | Gestion des EDR |
| **RMC** | Chroniques SSYf, NER |

### Documentation de référence

- RM 4 — Services Système Fréquence (V02 — 2026-01-01)
- Documentation technique de référence (DTR) V3 (chapitre 4.1)
- Accord opérationnel de bloc RFP (version 2026-04-01)
- Guide RACOON V1.6 (janvier 2026)

## Articles de la KB associés

- [Agrégation — Processus](../../agregation/processus/index.md)
- [AO Réserves Rapide et Complémentaire](ao-reserves-rapide-complementaire.md)

## Notes de mise à jour

| Date | Version | Changement détecté |
|---|---|---|
| 2026-05-29 | Scraping initial | Connexion PICASSO opérationnelle depuis 2025-04-02 ; indemnité SA 2026 = 119,72 €/hMW |
