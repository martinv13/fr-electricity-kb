---
source_id: rte-regles-marche
statut: en-vigueur
date_publication:
remplace: []
remplace_par: []
validite: []
# Corpus P2 : versions indépendantes par chapitre (voir tableau Documents).
---

# Règles de marché RTE

| Champ | Valeur |
|---|---|
| **Type** | PDF référence (collection) |
| **Émetteur** | RTE |
| **URL officielle** | [Bibliothèque RTE](https://www.services-rte.com/fr/la-bibliotheque.html) |
| **Fichier local** | `sources/rte-regles-marche/pdf/` |
| **Version / date** | Voir tableau chapitres ci-dessous |
| **Cadence de mise à jour** | À chaque release (versions indépendantes par chapitre) |
| **ID dans sources.yml** | `rte-regles-marche` |

## Périmètre

Les Règles de Marché RTE constituent le référentiel contractuel et opérationnel
encadrant la participation des acteurs aux marchés de l'électricité en France.
Elles définissent les modalités précises de programmation, d'ajustement, de responsabilité
d'équilibre, d'effacement (NEBCO) et d'échanges aux interconnexions.
Elles sont opposables aux acteurs signataires d'un accord de participation.

## Chapitres disponibles

| Chapitre | Titre | Version | Fichier |
|---|---|---|---|
| RM 0 | Dispositions générales | V2 — 2026-01-01 | `rm-0-dispositions-generales.pdf` |
| RM 1 | Dispositif de programmation | V02 — 2026-01-01 | `rm-1-programmation.pdf` |
| RM 2 | Mécanisme d'ajustement | V02 — 2026-01-01 | `rm-2-mecanisme-ajustement.pdf` |
| RM 3 | Dispositif de responsable d'équilibre | V02 — 2026-01-01 | `rm-3-responsable-equilibre.pdf` |
| RM 5 | NEBCO | V01 — 2025-09-01 | `rm-5-nebco.pdf` |
| RM 6 | Importations et exportations | V01 — 2024-12-01 | `rm-6-import-export.pdf` |
| RM RR-RC | Réserves Rapide et Complémentaire | V6 — 2026-04-01 | `rm-rr-rc.pdf` |

---

## Résumés par chapitre

### RM 0 — Dispositions générales

**Objet** : cadre juridique et contractuel commun à l'ensemble des chapitres des Règles de Marché.

**Sections principales :**

- **0.A Définitions** (très volumineuse) : glossaire de plus de 100 termes utilisés dans tous les chapitres —
  Accord de Participation, EDP, EDA, OE/EDE, RE, RP, PRE, PMPH/PMPB, etc.
- **0.B–0.D** : préambule, entrée en vigueur, modalités de révision des chapitres.
- **0.E–0.H** : responsabilité contractuelle, mandat échanges de données, cession/transfert, force majeure.
- **0.I–0.K** : règlement des différends, territorialité, droit et langue applicables.
- **0.M–0.N** : confidentialité des informations commercialement sensibles ; données personnelles (RGPD).
- **0.O Indicateurs et publications** : liste exhaustive des données publiées par RTE en temps réel
  et en différé (PRE, PMPH, PMPB, volumes ajustement, marges, etc.).
- **0.P–0.Q** : accès au SI RTE (certificat PKI, habilitations) ; modalités d'échanges opérationnels.
- **0.T** : procédures en situation d'état d'urgence et reconstitution du réseau (suspension des marchés).
- **0.FT1** : fiche technique — flux financiers entre OE/EDE et fournisseurs dans le cadre du NEBCO
  (calcul détaillé du versement, modèles de versement réglementé et contractuel).
- **0.FT2** : fiche technique — méthodes pour l'établissement de la Courbe de Référence des EDA
  (rectangle, prévision, historique, etc.).

**Annexes clés :**
0.A4 (modèle de garantie bancaire à première demande),
0.A5 (avenant garantie), 0.A6 (lettre d'appel), 0.A7 (mandat SEPA).

---

### RM 1 — Dispositif de programmation

**Objet** : obligations de programmation des injections et soutirages à RTE.

**Sections principales :**

- **1.E–1.F** : qualification du Responsable de Programmation (RP) ; notion de périmètre de programmation ;
  Entité de Programmation (EDP) — un site ou un groupe de sites géographiquement proches.
- **1.G** : qualification des EDP (déclaration dans GIPSE avant toute transmission).
- **1.I Programme d'appel** : format quintuplet (puissance active + 4 chroniques de réserve) ;
  résolutions 5/15/30 min ; ouverture J-7 ; version initiale attendue J-1 12h30 ;
  heure limite d'accès réseau J-1 16h30 ; actualisations jusqu'à J 22h via TOPASE.
- **1.I Programme de marche** : transmis par le Receveur d'Ordre de l'EDA après activation d'une offre.
- **1.I.5** : procédure en cas d'indisponibilité non programmée du réseau.
- **1.R** : modalités GRD — Programme d'Appel Agrégé (constitué par le GRD de rang 1 pour
  les installations RPD non marginales).
- **1.S** : dispositions transitoires — phase d'augmentation des guichets de programmation.

**Annexes clés :**
1.A1 (formulaire de demande qualité RP), 1.A2 (accord de participation RP),
1.A3 (modèle périmètre de programmation), 1.A4 (accord de rattachement au périmètre d'un RP tiers).

---

### RM 2 — Mécanisme d'ajustement

**Objet** : règles régissant les offres d'ajustement soumises par les EDA (réserve tertiaire manuelle).

**Sections principales :**

- **2.E–2.F** : qualification EDA et gestion du périmètre d'ajustement ; plusieurs types d'EDA selon
  le type d'installation (injection RPT, injection RPD, soutirage, sites profilés sans compteur communicant).
- **2.G** : qualification des EDA — critères techniques (temps de réponse, modulations min/max),
  suivi de la conformité des offres.
- **2.J Constitution des offres** : élaboration (sens, prix, contraintes techniques) ;
  types d'offres (standards pour MARI/TERRE/PICASSO ; spécifiques pour TOPASE) ;
  soumission ; prise en compte et refus.
- **2.K Utilisation par RTE** : interclassement (préséance technico-économique) ;
  motifs d'ajustement (équilibre, congestions, reconstitution services système) ;
  activation/désactivation des offres.
- **2.L Contrôle du réalisé** : courbe de charge EDA, courbe de référence, écart de programmation,
  volume réalisé (niveau site et agrégé).
- **2.M Valorisation** : volume attendu théorique et effectif ; rémunération au prix de l'offre
  (offres standards) ou au prix marginal (offres spécifiques) ; pénalités défaillance ;
  pénalités MARI (défaillance sur plateforme européenne).
- **2.P Indicateurs** : publications du coût des ajustements, PMPH/PMPB en temps réel.
- **2.S** : cadre dérogatoire pour offres inférieures à 10 MW ; appels d'offres expérimentaux
  pour congestions réseau.

**Annexes clés :**
2.A1 (formulaire EDA), 2.A2 (accord de participation EDA),
2.A4 (accord de rattachement RE-EDA), 2.A6 (définition des triplets).

---

### RM 3 — Dispositif de responsable d'équilibre

**Objet** : règles du mécanisme de responsabilité d'équilibre — le document le plus volumineux (≈ 160 pages).

**Sections principales :**

- **3.E–3.F** : qualification du RE ; composition du périmètre RPT (sites injection, soutirage,
  stockage, acheteurs de pertes) ; conditions de rattachement et évolution en temps réel.
- **3.I Échanges de blocs** : Notification d'Échange de Blocs RE-Site (NEB RE-Site) ;
  Programme d'Échange de Blocs (PEB) — déclaration de J-2 à J, modification possible
  jusqu'à heure limite d'accès réseau.
- **3.L Contrôle des énergies** : décompte RPT (données RTE) et RPD (transmises par les GRD) ;
  reconstitution des flux pour les sites sans courbe de charge fine ;
  calcul de l'écart au pas de 30 min ; réconciliation temporelle (régularisation annuelle).
- **3.M Valorisation** : écart facturé au PRE (= PMPH ou PMPB selon sens et tendance système) ;
  soutirage physique (compensation pertes réseau) ; modalités particulières pour les
  flexibilités réseau sous obligation d'achat.
- **3.N Facturation** : mensuelle (écarts, transactions) ; annuelle (reconstitution) ; contestation.
- **3.O Sécurisation financière** : montant de la garantie bancaire selon catégorie d'acteur ;
  initialisation pour nouveau RE ; renouvellement ; encours autorisé ; appel de garantie.
- **3.Q Économie système** : compte "Ajustements-Écarts" (neutralité financière de RTE) ;
  gestion des écarts aux frontières synchrones ; compensation des pertes RPT.
- **3.R Modalités GRD** : très développé — relations RTE/GRD, GRD/RE, modalités d'estimation
  des courbes de charge pour les sites profilés (plus de 50 pages).

**Annexes clés :**
3.A1 (formulaire RE), 3.A2 (KYC), 3.A5 (déclaration périmètre d'équilibre),
3.AA (contrats avec GRD par zone).

---

### RM 5 — NEBCO

**Objet** : règles du mécanisme NEBCO (Notification d'Échanges de Blocs de COnsommation) —
valorisation des effacements et modulations de consommation sur les marchés de l'énergie.

**Sections principales :**

- **5.E Qualification de l'OE** : agrément technique RTE (dossier + tests de pilotage) ;
  capacité minimale de 100 kW par site rattaché ;
  qualification spécifique pour les sites profilés sans compteur communicant GRD (processus complexe).
- **5.F Périmètre d'effacement** : conditions de rattachement d'un site (accord du site, indépendant
  du fournisseur) ; capacité de modulation maximale certifiée ;
  facteur d'impact par poste source (limitation liée au réseau) ;
  Effacement Indissociable de la Fourniture (EIF) — cas des sites multi-fournisseurs.
- **5.I Programmation des modulations** : déclaration des programmes de modulation
  dès 9h J-1 jusqu'à 1h avant le début du pas ; information automatique des RE et GRD concernés.
- **5.L Contrôle du réalisé** :
  courbe de consommation (données télérelevées ou profilées GRD) ;
  courbe de référence (5 méthodes déclarées avant J : rectangle double référence corrigée,
  prévision, historique, rectangle algébrique, méthode des panels) ;
  chroniques de modulation réalisées ; bilans et ratios énergétiques mensuels
  (contrôle des modulations à la hausse).
- **5.M** : valorisation — versement fournisseur calculé selon les méthodes définies en RM 0 FT1.
- **5.S** : expérimentation de la sous-mesure pour les sites sans télérelevé fin.

**Annexes** : accord de participation NEBCO ; formulaires d'agrément technique ;
modèles de rattachement de sites.

---

### RM 6 — Importations et exportations

**Objet** : modalités d'accès aux interconnexions françaises pour les acteurs utilisant
des capacités d'import/export allouées.

**Sections principales :**

- **6.D–6.E** : participation par accord conclu avec RTE ; habilitation par interconnexion
  (création, suspension, suppression) distincte de l'accord de participation.
- **6.F Transactions** : types — périodique (longue durée), journalière (allocations J-1),
  intrajournalière (allocations ID) ; création/suppression ; désignation et changement de RE.
- **6.G** : qualification des transactions (validation par RTE).
- **6.I Processus de nomination** : horaires de nomination par type de transaction et par frontière ;
  fermeté des programmes aux frontières acceptés ; modes dégradés.
- **6.S Conditions particulières** : règles spécifiques à chaque interconnexion —
  Angleterre (IFA, ElecLink), Belgique/Allemagne (couplage de marché), Suisse, Espagne/Italie.

**Annexes clés :**
6.A1 (formulaire participation), 6.A2 (accord de participation),
6.A4 (accord de rattachement à un périmètre d'équilibre),
6.A5–6.A6 (formulaires de création/résiliation de transactions).

---

### RM RR-RC — Réserves Rapide et Complémentaire

**Objet** : règles de contractualisation et d'exploitation des réserves tertiaires manuelles
(mFRR françaises) — la Réserve Rapide (RR) et la Réserve Complémentaire (RC, supprimée à
la date pivot RT20 prévue T4 2026).

**Sections principales :**

- **7.A Définitions** :
  **SPE0** — produit de capacité à haute disponibilité, issu de l'Appel d'Offres Périodique (AOP) ;
  **SPE Hausse / SPE Baisse** — produits standard au pas horaire, issus des appels d'offres
  journaliers (AOJ) ; liste d'engagement (EDA engagées sur une plage horaire) ; agrément
  (condition technique pour proposer des capacités RR-RC).
- **7.D Contractualisation** : prérequis — accord de participation EDA actif + accord RE actif.
  Deux types d'AO coexistent depuis V5 (remplacement de l'AO annuel par le règlement EB) :
  - **AOP (Appel d'Offres Périodique)** : trimestriel en 2026 (dérogation CRE), couverture sur
    plusieurs mois, produit SPE0 ;
  - **AOJ (Appel d'Offres Journalier)** : complément de volume, produit SPE Hausse (depuis RT17)
    et SPE Baisse (depuis RT17, notifié 2026-05-06).
- **7.H Produits et évolutions (dates pivot V6)** :
  - Jusqu'à **RT18** (T4 2026) : RR hausse = AOP (SPE0) + AOJ (SPE0 en complément).
  - À partir de **RT18** : RR hausse = AOP (SPE0 uniquement) + AOJ (SPE Hausse uniquement).
  - À partir de **RT17** (notifié 2026-05-06) : RR baisse = AOJ (SPE Baisse, 500 MW).
  - À partir de **RT19** (T4 2026) : nouveau dimensionnement mFRR.
  - À partir de **RT20** (T4 2026) : **fin de la Réserve Complémentaire**.
- **7.I–7.J Programmation et offres** : listes d'engagement transmises J-1 ;
  obligation de soumettre les offres correspondantes sur le MA.
- **7.L Contrôle des engagements** : défaillances et pénalités ; tests d'activation périodiques ;
  compteur d'échecs avec seuil de résiliation.
- **7.M Valorisation** : rémunération de capacité (prix marginal AOP/AOJ) ;
  énergie activée valorisée via le MA.

**Annexes clés :**
7.AA0 (règlement de consultation AOP/AOJ),
7.AA1 (accord de participation RR-RC),
7.AA4 (cahier des charges raccordement SI téléconduite RTE).

---

## Articles de la KB associés

- [Agrégation — Processus](../agregation/processus/index.md) (RM 1, RM 3)
- [Agrégation — Obligations](../agregation/obligations/index.md) (RM 0, RM 1, RM 3)
- [Référentiel — Entités](../referentiel/entites/index.md) (RM 3 pour RE ; RM 1 pour RP)

## Notes de mise à jour

| Date | Version | Changement détecté |
|---|---|---|
| 2026-05-29 | Inventaire initial | Identification des 7 chapitres sur la bibliothèque RTE |
| 2026-05-30 | V2/V02 — 2026-01-01 | RM 0 V2, RM 1 V02, RM 3 V02 téléchargés et convertis. Délibérations CRE n°2025-266 (02/12/2025) et n°2025-275 (17/12/2025) pour RM 0. |
| 2026-05-30 | RR-RC V6 — 2026-04-01 | Téléchargé et converti. Résumé mis à jour : AOP trimestriel, SPE Baisse (RT17), fin RC (RT20 T4 2026). |
