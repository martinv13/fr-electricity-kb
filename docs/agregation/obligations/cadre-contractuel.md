# Cadre contractuel

Accords et contrats requis pour exercer l'agrégation de production renouvelable : accords
de participation RP et RE avec RTE, contrat GRD-RE avec les gestionnaires de distribution,
code EIC et garanties financières.

Périmètre : cette page couvre **les conditions d'accès** (ce qu'il faut signer et
maintenir). La mise en œuvre opérationnelle (déclarations de périmètre, flux de données)
est en [Gestion de périmètre](../processus/gestion-perimetre.md).

## Accords de participation requis

Chaque qualité nécessite un accord de participation distinct, approuvé par la CRE et signé
avec RTE.

### Responsable de Programmation (RP)

1. Compléter le formulaire d'acquisition de la qualité RP (annexe 1.A1 du RM 1) et fournir
   les documents listés dans l'annexe.
2. Déclarer les éléments constitutifs du périmètre de programmation (annexe 1.A3 du RM 1).
3. Réaliser les tests SI préalables : accès TOPASE (certificat PKI) et GIPSE.
4. Déclarer la résolution des programmes (30 min, 15 min ou 5 min) dans GIPSE avant la
   première transmission.

### Responsable d'Équilibre (RE)

1. Formulaire d'acquisition de la qualité RE (annexe 3.A1 du RM 3), avec KYC (annexe 3.A2).
2. Garantie bancaire conforme au modèle annexe 0.A4 du RM 0 (montant minimal : art. 3.0.1
   du RM 3).
3. Déclaration du périmètre d'équilibre initial (annexe 3.A5 du RM 3).
4. Signature des contrats GRD pour les sites raccordés au RPD (annexes 3.AA du RM 3).

## Code EIC

Identifiant européen obligatoire pour tout acteur de marché. Demande auprès du Bureau Local
de Codification RTE (formulaire en ligne).

- Code EIC de **type X** : requis pour la qualité RE.
- Code EIC de **type W** : peut être requis pour les périmètres de programmation
  spécifiques.

## Garantie financière (RE)

Le RE doit maintenir en permanence une **Garantie Financière** auprès de RTE, composée de
deux instruments depuis RM 3 V02 :

- **Garantie à première demande** (bancaire) : instrument principal, modèle strict annexe
  0.A4 des Dispositions Générales (RM 0). Montant minimal défini par l'article 3.0.1 du
  RM 3 selon la catégorie d'acteur.
- **Dépôt de Liquidités** : instrument transitoire pouvant compléter ou remplacer
  temporairement la garantie bancaire dans certains cas (nouvelles désignations RE,
  dépassements de Limite Journalière d'Échanges). À régulariser par une garantie bancaire
  dans les 60 jours.

Tout défaut de garantie entraîne la résiliation de l'accord de participation après mise en
demeure restée sans effet sous 5 jours ouvrés.

## Contrat GRD-RE

L'agrégateur qui exerce la qualité de **Responsable d'Équilibre** doit signer un **contrat
GRD-RE** avec chaque GRD (Enedis et ELD concernées) pour les sites de son périmètre
d'équilibre raccordés au réseau de distribution.

Ce contrat est distinct de l'accord de participation RE signé avec RTE (RM 3) ; il régit
spécifiquement la relation bilatérale GRD–RE pour :

- La déclaration des éléments du périmètre d'équilibre (annexes 3.AA du RM 3).
- La transmission des données nécessaires à la reconstitution des flux.
- L'accès aux prestations annexes du catalogue Enedis RE.

Les flux de données et la reconstitution des écarts associés à ce contrat sont détaillés
en [Gestion de périmètre](../processus/gestion-perimetre.md).

## Obligations liées à l'installation ENR

Indépendamment des accords avec RTE, le producteur doit :

- Disposer d'un CART (réseau de transport) ou d'un CARD (réseau de distribution) selon son
  point de raccordement.
- Déclarer son projet ENR dans le cadre des S3REnR (Schémas Régionaux de Raccordement aux
  Réseaux des Énergies Renouvelables) avant la mise en service.

Source : [RM 0](../../sources/rte-regles-marche.md) ·
[RM 1](../../sources/rte-regles-marche.md) ·
[RM 3](../../sources/rte-regles-marche.md) ·
[Prestations Enedis RE](../../sources/enedis-prestations-re.md).

Voir aussi : [Programmation](programmation.md) ·
[Gestion de périmètre](../processus/gestion-perimetre.md).
