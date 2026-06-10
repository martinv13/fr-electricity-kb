# Obligations règlementaires et contractuelles

Textes applicables et obligations propres à l'exercice de l'activité de fourniture
d'électricité en France : autorisation de fourniture, contrats GRD-F, GRD-RE, accord
de participation RTE, garanties financières, lignes directrices CRE, régulation
prudentielle CRE.

---

## Textes de référence

| Texte | Émetteur | Objet | Version |
|---|---|---|---|
| [TURPE 7 HTA-BT](../../sources/cre-deliberations/turpe7-hta-bt.md) | CRE | Tarif d'acheminement sur le réseau de distribution | En vigueur 2025-08-01 |
| [Délibération n°2025-246](../../sources/cre-deliberations/regulation-prudentielle-2025-246.md) | CRE | Régulation prudentielle — règles transitoires et guichet à blanc | 13 nov. 2025 |
| Code de l'énergie — art. L.333-1 | Légifrance | Autorisation de fourniture | — |
| Code de l'énergie — art. L.337-7 | Légifrance | Tarifs réglementés de vente (TRV) | — |
| Code de l'énergie — art. L.221-1 et s. | Légifrance | Obligation triennale CEE | — |
| Code de l'énergie — art. L.316-1 et s. | Légifrance | Nouveau mécanisme de capacité (loi 2025-127) | En vigueur nov. 2026 |
| [Arrêté du 18 mars 2026 (NOR : ECOR2603071A)](../../sources/legifrance-code-energie/arrete-meca-capacite-2026.md) | Ministère de l'Économie | Règles opérationnelles du mécanisme de capacité | En vigueur nov. 2026 (au plus tard) |

---

## Autorisation de fourniture

Tout fournisseur vendant de l'électricité à des clients raccordés en France doit obtenir
une **autorisation de fourniture** délivrée par la CRE (art. L.333-1 du code de l'énergie).

Conditions d'obtention :

- Capacité financière suffisante (garanties bancaires, capital).
- Accès à des sources d'approvisionnement (contrats d'achat, positions sur les marchés).
- Système d'information pour la gestion des clients et des échanges de données avec Enedis.

L'autorisation peut être suspendue ou retirée en cas de manquements graves (défaut de
paiement TURPE, absence de couverture des risques d'équilibre).

---

## Contrats obligatoires

### Contrat GRD-F (avec Enedis)

Signé entre le fournisseur et chaque GRD sur lequel il fournit. Il encadre :

- Les échanges de données de comptage (soutirage des clients).
- Les processus de changement de fournisseur (délais, formats B2B).
- Les modalités de facturation du TURPE.
- L'accès à la plateforme SGE d'Enedis (données Linky).

### Accord de participation RE (avec RTE)

Le fournisseur en **Contrat Unique** désigne le RE pour ses clients et doit s'assurer
qu'un accord de participation RE (RM 3) est en place. S'il est lui-même RE, il signe
directement l'accord (annexe 3.A1 du RM 3, garantie bancaire incluse).

### Contrat GRD-RE (avec Enedis, si le fournisseur est RE)

Le fournisseur qui agit comme **Responsable d'Équilibre** doit signer un contrat GRD-RE
avec chaque GRD sur lequel des sites sont rattachés à son périmètre. Il encadre le
processus de reconstitution des flux de soutirage.

Ce contrat comprend deux volets :

- **Conditions générales** : définies dans les chapitres A, B, E et F du Chapitre 3 des
  Règles de Marché RTE, applicables à tous les RE et tous les GRD.
- **Conditions particulières Enedis** : document Enedis-MOP-CF_040E (remplace
  Enedis-FOR-CF_04E), propres au périmètre Enedis.

??? quote "Source — enedis-documentation · Enedis-MOP-CF_040E, page 1"
    > Le contrat entre un Responsable d'Equilibre et Enedis, appelé contrat GRD-RE,
    > relatif au processus de reconstitution des flux dans le cadre du dispositif de RE,
    > tel que décrit dans la section 2 des règles élaborées par RTE, comprend :
    > - des conditions générales, applicables à tous les RE et tous les GRD, formées par
    >   les chapitres A, B, E et F de la section 2 des Règles [...] ;
    > - des conditions particulières, spécifiques à Enedis.
    > Le présent document constitue les conditions particulières spécifiques à Enedis.

---

## TURPE — Tarif d'utilisation des réseaux

Payé par le fournisseur à Enedis (ou facturé directement au client selon le mode de
facturation). Identique pour tous les fournisseurs.

**Composantes principales (TURPE 7 HTA-BT, en vigueur 2025-08-01) :**

| Composante | Abréviation | Fréquence |
|---|---|---|
| Composante annuelle de gestion | CG | Annuelle / par PDL |
| Composante annuelle de comptage | CC | Annuelle / par PDL |
| Comptage non communicant (si pas Linky) | CACNC | Bimestrielle — 6,48 €/2 mois |
| Composante annuelle de soutirage | CS | Annuelle / par kVA souscrit |
| Dépassements de puissance souscrite | CMDPS | Mensuelle / par kVA de dépassement |
| Énergie réactive | CER | Trimestrielle |

**Évolution TURPE 7 :** +7,7 % au 1er février 2025, puis proche inflation aux 1er août
2026, 2027, 2028.

Source : [TURPE 7 HTA-BT](../../sources/cre-deliberations/turpe7-hta-bt.md).

---

## CEE — Certificats d'Économies d'Énergie

Les fournisseurs dépassant le seuil légal de livraisons d'énergie ont une **obligation
triennale de CEE** (art. L.221-1 et s. du code de l'énergie, loi POPE 2005).

**Unité** : 1 CEE = 1 kWh cumac (économies annuelles cumulées sur la durée de vie de
l'équipement, actualisées à 4 %/an).

**Trois voies de conformité :**

1. Financer directement des opérations d'économies d'énergie chez les clients
   (via fiches d'opérations standardisées — FOS — ou opérations spécifiques).
2. Acheter des CEE sur le marché secondaire auprès d'acteurs éligibles non-obligés
   (collectivités, entreprises, associations).
3. Contribuer financièrement à des programmes d'accompagnement labellisés.

Les CEE sont déposés et annulés sur le registre national **emmy.fr**, contrôlé par le
Pôle National des CEE (PNCEE).

**Période 5 (P5 — 2022-2025)** : objectif ~2 400 TWh cumac. Bonifications
(« Coups de Pouce ») plafonnées à **25 % de l'obligation**, recentrées sur la
décarbonation et les objectifs sociaux (décret n° 2021-712 du 3 juin 2021).

**Pénalité** en cas de non-respect : **0,015 €/kWh cumac** manquant (versée au Trésor public) ; à partir de P4 également possible une sanction jusqu'à 4-6 % du CA HT.

Source : [Dispositif CEE — ecologie.gouv.fr](../../sources/ecologie-gouv/cee.md).

---

## Mécanisme de capacité — Obligation fournisseur

Les fournisseurs sont **acteurs obligés** du mécanisme de capacité : ils doivent justifier
qu'ils couvrent la consommation de leur portefeuille client lors des périodes de pointe
hivernale.

### Ancien mécanisme (AL 2017-2026, clôture comptable 2028)

- Les fournisseurs acquièrent des **Garanties de Capacité (GC)** — de gré-à-gré ou lors
  des sessions EPEX — pour couvrir leur obligation calculée sur la consommation des
  clients lors des **jours PP1** (15 j/an, plages 7h-15h et 18h-20h).
- Contrôle en AL+3 ; écarts donnent lieu à un règlement financier au prix de référence
  des écarts en capacité (PREC).
- Frais RTE : **4 €/MW** de puissance de référence/an (périmètre RPT) et **7 €/MW/an**
  (périmètre RPD via GRD).

### Nouveau mécanisme (PL 2026-2036, opérationnel novembre 2026)

Les fournisseurs titulaires d'une autorisation L.333-1 sont des **Contributeurs** de plein
droit : ils n'achètent plus de garanties de capacité mais acquittent une **Quote-Part de
Contribution** (taxe) collectée par RTE, assise sur la consommation de leur portefeuille
pendant les Périodes de Pointe (signal PP unique).

#### Déclaration obligatoire auprès de RTE

???+ quote "Source — legifrance-code-energie/arrete-meca-capacite-2026 · Art. D.1.2"
    > Tout Contributeur au Mécanisme de Capacité est tenu d'adresser à RTE le formulaire
    > d'identification figurant en Annexe ANN-XX des Règles. Ce formulaire permet à RTE de
    > recueillir les éléments lui permettant d'établir le montant de la Quote-Part de
    > Contribution et de Notifier les montants dus à chaque Contributeur, conformément à
    > l'article L.322-18 du code des impositions sur les biens et services.

Pièces à joindre : autorisation de fourniture (L.333-1), copie K-bis < 3 mois, mandat
de prélèvement SEPA (ANN-XIX), coordonnées d'un interlocuteur.

Exception : les anciens Acteurs Obligés ayant reçu une notification d'obligation au titre de
l'AL 2024 sont dispensés de l'envoi du formulaire (mais doivent répondre sur demande de RTE).

#### Périmètre de Contribution

Le périmètre d'un Contributeur comprend tous les Sites de Soutirage rattachés à ce
fournisseur dont il assure la fourniture.

???+ quote "Source — legifrance-code-energie/arrete-meca-capacite-2026 · Art. D.1.4.1"
    > Un Site de Soutirage raccordé au Réseau d'un GR et faisant l'objet d'un Contrat Unique
    > est obligatoirement rattaché au Périmètre de son Fournisseur, signataire d'un Contrat
    > GRD-F avec le GR auquel est raccordé le Site. Le Consommateur signataire d'un Contrat
    > Unique, ou son Fournisseur, n'a pas à effectuer de démarche spécifique auprès du GR
    > pour le rattachement du Site de Soutirage au Périmètre du Fournisseur.

Pour les Sites sous **Contrat Unique** (cas standard du portefeuille B2B/résidentiel) : le
rattachement au périmètre du fournisseur est automatique — aucune démarche GR requise.

Pour les Sites **sans Contrat Unique** (Consommateur multi-fournisseurs, CART-C, etc.) : le
fournisseur doit déclarer le périmètre au GR de raccordement (formulaire ANN-XXI) avant le
1er Jour du Mois précédant le début de la PL.

#### Calcul de la Quote-Part

Voir [Briques de coûts — Contribution au mécanisme de capacité](../briques-de-couts/contribution-capacite.md) pour
la formule Quotient × Puissance de Référence.

Sources : [Mécanisme de capacité AL 2017-2026](../../sources/rte-offres-service/mecanisme-capacite-al-2017-2026.md) ·
[Nouveau mécanisme de capacité PL 2026-2036](../../sources/rte-offres-service/nouveau-mecanisme-capacite.md) ·
[Arrêté du 18 mars 2026 — Règles du mécanisme de capacité](../../sources/legifrance-code-energie/arrete-meca-capacite-2026.md).

---

## TRV — Tarifs Réglementés de Vente

Proposés par EDF et les ELD aux clients éligibles (BT ≤ 36 kVA, puissance ≤ 36 kVA).
Les sites C1-C3 sont obligatoirement en offre de marché. Le niveau des TRV est fixé
par arrêté ministériel sur avis conforme de la CRE (art. L.337-7).
