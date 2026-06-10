---
source_id: rte-offres-service/service-decompte
statut: en-vigueur
date_publication: 2026-05-29
remplace: []
remplace_par: []
validite: []
---

# Service de décompte RTE

| Champ | Valeur |
|---|---|
| **Type** | Page web scrappée |
| **Émetteur** | RTE |
| **URL officielle** | [service-de-decompte-differencier-les-flux-d-energie-pour-acceder-aux-marches](https://www.services-rte.com/fr/decouvrez-nos-offres-de-services/service-de-decompte-differencier-les-flux-d-energie-pour-acceder-aux-marches.html) |
| **Fichier local** | `sources/rte-offres-service/md/service-de-decompte-differencier-les-flux-d-energie-pour-acceder-aux-marches.md` |
| **Scraping** | 2026-05-29 |

## Périmètre

Service permettant de **différencier et d'affecter à des responsables d'équilibre distincts**
les flux d'énergie sur un site ou entre un site de tête et un site en décompte. Nécessaire
notamment pour les installations bénéficiant d'un soutien public (OA, CR) souhaitant
accéder aux marchés, ou pour les producteurs partageant un site avec un consommateur.

## Points clés

### Options disponibles

**Option 1 — Consommateur en décompte (avec mesure)** :
Identifier les flux d'énergie d'un consommateur raccordé en aval d'un site de tête RPT,
afin qu'il puisse choisir librement son fournisseur et/ou valoriser sa production.

**Option 2 — Consommateur en décompte (mode déclaratif)** :
Variante sans dispositif de comptage supplémentaire, sur la base de déclarations.

**Option 3 — Producteur en décompte** :
Identifier les flux d'énergie d'un producteur raccordé en décompte d'un site de tête,
pour lui permettre de valoriser librement sa production sur le marché.

**Option 4 — Production sur site consommateur (même SIRET)** :
Affecter à des RE distincts l'énergie consommée et l'énergie produite sur un même site.
Permet au producteur de valoriser sa production sur le marché indépendamment de son
contrat de fourniture.

**Options 5/6 — Obligation d'achat ou Complément de Rémunération** :
Différencier les flux d'énergie à la maille du contrat OA ou CR :

- Site producteur raccordé au RPT (option 5).
- Site producteur en décompte (option 6).

### Cas d'usage typiques (KB)

- Producteur ENR sous OA/CR souhaitant accéder au MA ou à NEBCO pour la part hors
  contrat de soutien (cas courant pour les installations avec dépassement de la capacité
  couverte par l'OA/CR).
- Producteur co-implanté sur un site industriel souhaitant affecter la production à
  un RE différent de celui du site consommateur.

### Prérequis

- Installation de **dispositifs de comptage** RTE permettant l'individualisation des
  flux (coûts tarifés via la délibération CRE n° 2022-27).
- Souscription via signature d'un **contrat de prestations annexes** avec RTE.
- Possible même sans CART (contrat d'accès au réseau de transport).

### Documentation de référence

- Délibération CRE n° 2022-27 du 2022-01-27 (tarification des prestations annexes).
- RM 3 — Chapitre 3 des Règles de Marché (périmètre d'équilibre).
- Bibliothèque RTE : Contrat de Prestations Annexes (rubrique « mécanismes et prestations
  annexes » / sous-rubrique « Prestations annexes »).

## Articles de la KB associés

- [Agrégation — Processus](../../agregation/processus/index.md)
- [Source RM 3](../rte-regles-marche.md#rm-3--dispositif-de-responsable-déquilibre)

## Notes de mise à jour

| Date | Version | Changement détecté |
|---|---|---|
| 2026-05-29 | Scraping initial | — |
