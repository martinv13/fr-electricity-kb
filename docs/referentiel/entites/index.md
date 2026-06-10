# Entités du secteur électrique français

Fiches canoniques des acteurs du marché. Chaque fiche couvre le statut réglementaire,
les missions et le périmètre d'intervention. Les rôles spécifiques à une activité
(agrégation, fourniture) sont détaillés dans les sections correspondantes.

---

## RTE — Gestionnaire du Réseau de Transport (GRT)

RTE est le gestionnaire du réseau public de transport d'électricité français (filiale
indépendante d'EDF). Missions :

- **Équilibre en temps réel** : mobilise les réserves (ajustement, services système
  fréquence) pour maintenir la fréquence à 50 Hz.
- **Gestion des mécanismes de marché** : mécanisme d'ajustement, NEBCO, FCR/aFRR,
  mécanisme de capacité.
- **Accès au réseau** : établit les CART (contrats d'accès au réseau de transport) et fixe
  le TURPE HTB avec la CRE.

---

## Enedis — Gestionnaire du Réseau de Distribution (GRD)

Enedis gère le réseau de distribution en France métropolitaine hors zones ELD. Missions :

- Raccordement des sites consommateurs et producteurs (HTA/BTA).
- Comptage et transmission des données de soutirage aux responsables d'équilibre.
- Facturation du TURPE HTA-BT.

Les entreprises locales de distribution (ELD) assurent le même rôle sur leurs zones
(ex : Électricité de Strasbourg, SRD, Gaz et Électricité de Grenoble…).

---

## Responsable d'Équilibre (RE)

Acteur financièrement responsable de l'adéquation entre injections et soutirages au sein
de son **périmètre d'équilibre** avant chaque pas de livraison (1/4h).

**Obligations :**

- Signer l'accord de participation RE (annexes RM 3).
- Garantie bancaire (montant minimal : article 3.0.1 du RM 3).
- Déclarer les éléments de son périmètre à RTE et aux GRD concernés.

**Valorisation des écarts :**
Les écarts sont facturés au prix de règlement des écarts (PRE) calculé mensuellement.
Frais de gestion : 77 €/mois par transaction d'import/export ;
7,5 €/programme d'échange de blocs validé.

Tout acteur de marché doit soit être RE, soit en désigner un.

Source : [RM 3 — Responsable d'équilibre](../../sources/rte-regles-marche.md).

---

## Responsable de Programmation (RP)

Acteur ayant signé l'accord de participation RM 1 et habilité à transmettre des
**programmes d'appel** à RTE pour les installations de son périmètre de programmation.

Chaque installation ou groupe d'installations constitue une **EDP (Entité De Programmation)**,
déclarée dans GIPSE. La programmation est obligatoire pour les installations raccordées
au RPT et pour les installations non marginales raccordées au RPD.

**Conditions d'accès :** formulaire annexe 1.A1 du RM 1, déclaration des EDP (annexe 1.A3),
tests SI (TOPASE — certificat PKI requis, GIPSE).

**Heure limite de transmission :** J-1 à 16h30 (première version attendue à 12h30 au plus tard) ;
actualisations possibles jusqu'à J 22h à chaque guichet intrajournalier.

La liste des RP actifs est publiée par RTE (mise à jour mensuelle).

Source : [RM 1 — Programmation](../../sources/rte-regles-marche.md).

---

## EDP — Entité De Programmation

Unité élémentaire de programmation rattachée à un unique **périmètre de programmation**
(RM 1). Elle regroupe un ou plusieurs groupes de production, sites de stockage ou sites
de soutirage géographiquement proches, qui seront programmés ensemble par le RP.

Chaque EDP est déclarée dans **GIPSE** avant toute transmission de programme d'appel.
Sa résolution de programme (5, 15 ou 30 min) est également paramétrée dans GIPSE.

Une EDA (mécanisme d'ajustement) est toujours composée d'une ou plusieurs EDP —
le RP de ces EDP doit être la même personne morale que l'EDA.

Source : [RM 0 — Définitions](../../sources/rte-regles-marche.md) ·
[RM 1 — Programmation](../../sources/rte-regles-marche.md).

---

## EDA — Entité d'Ajustement

Groupe de sites participant au **mécanisme d'ajustement** (RM 2), rattaché au périmètre
d'ajustement d'un Acteur d'Ajustement. C'est à la maille de l'EDA que sont formulées
et activées les offres d'ajustement.

Plusieurs types selon le raccordement des sites :

| Type | Sites constitutifs |
|---|---|
| EDA Injection RPT | Groupes de production ou sites d'injection raccordés au RPT |
| EDA Injection RPD | Groupes de production ou sites d'injection raccordés au RPD |
| EDA Soutirage | Sites de consommation (télérelevés ou profilés) |

**Conditions :** qualification technique (tests de conformité des offres, critères de
temps de réponse et de modulation), puis déclaration dans GIPSE. Pour les EDA de type
injection, le RP des EDP constitutives doit être la même personne morale que l'EDA.

Source : [RM 2 — Mécanisme d'ajustement](../../sources/rte-regles-marche.md).

---

## EDC — Entité De Certification

Groupe de sites dont la capacité est **certifiée** dans le mécanisme de capacité.
Chaque EDC est gérée par un **TPC (Titulaire de Périmètre de Certification)**,
acteur responsable vis-à-vis de RTE des engagements de disponibilité de son périmètre
et de la vente des garanties de capacité (GC) sur le registre Rega.

Le TPC est soit l'exploitant des sites de l'EDC, soit un mandataire désigné par
l'exploitant. Dans le nouveau mécanisme (PL 2026-2036), le TPC remplace la
combinaison Titulaire d'EDC + Responsable de Périmètre de Certification (RPC)
du mécanisme précédent.

**Processus de certification :**

1. Le TPC dépose une demande de certification auprès de RTE pendant le guichet de
   certification (via GIPSE pour les capacités RPD).
2. RTE certifie les sites et délivre les GC correspondantes.
3. Le TPC propose ses capacités aux enchères organisées par RTE avant chaque
   période de livraison (hiver électrique).

**Frais :** 10 €/MW certifié (RTE) + 57 €/MW pour la part RPD (GRD) ; 500 €/an par
compte pour les frais fixes.

Source : [RTE — Mécanisme de capacité](../../sources/rte-offres-service/mecanisme-capacite-al-2017-2026.md).

---

## CRE — Commission de Régulation de l'Énergie

Autorité administrative indépendante régulant les marchés de l'électricité et du gaz.
Missions principales :

- Approbation des règles de marché RTE et fixation des TURPE.
- Contrôle du bon fonctionnement des marchés et de la concurrence.
- Délibérations sur les tarifs réglementés de vente (TRV).

---

## Agrégateur de production ENR

Acteur qui regroupe un **portefeuille de sites de production** renouvelables (éolien
terrestre, photovoltaïque, hydraulique fil de l'eau, biomasse…) au sein d'un périmètre
d'équilibre commun, et porte pour leur compte les qualités réglementaires et la
valorisation marchande. Il cumule généralement deux qualités :

| Qualité | Obligation | Règle de marché |
|---|---|---|
| Responsable de Programmation (RP) | Transmettre les programmes de production à RTE | RM 1 |
| Responsable d'Équilibre (RE) | Porter la responsabilité financière des déséquilibres | RM 3 |

Un seul accord de participation est possible par qualité ; la plupart des agrégateurs
détiennent les deux simultanément.

Un producteur ENR peut désigner comme RE/RP un acteur **distinct de son fournisseur**
(agrégateur indépendant) — configuration habituelle pour les parcs confiés à un
spécialiste de l'agrégation plutôt qu'au fournisseur du site de consommation associé.

Les services, régimes de valorisation et processus opérationnels de cet acteur sont
détaillés dans la section [Agrégation](../../agregation/index.md).

---

## Producteur ENR

Producteur d'électricité renouvelable raccordé au réseau public (RPT ou RPD). Il doit
**obligatoirement désigner un RE** (art. L.321-15 du code de l'énergie) et peut :

- Être lui-même RE (s'il dispose de l'accord de participation RTE) ;
- Déléguer à un agrégateur (contrat d'agrégation ou de portage RE).

L'aléa de production de la filière conditionne le coût du portage RE (risque de
déséquilibre) et le mode de valorisation typique (obligation d'achat, complément de
rémunération ou marché — voir [Valorisation](../../agregation/valorisation/index.md)).

Source : [RM 3 — Responsable d'équilibre](../../sources/rte-regles-marche.md).
