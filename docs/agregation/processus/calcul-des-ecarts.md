# Calcul des écarts et reconstitution des flux

!!! info "Document de référence — mécanisme, pas processus opérationnel"
    Cette page décrit **comment** les écarts d'un Responsable d'Équilibre sont constitués
    et corrigés dans le temps. Ce n'est pas un acte que l'agrégateur pilote directement :
    c'est le mécanisme de calcul aval (RTE + Enedis) dont la connaissance est indispensable
    pour comprendre les coûts d'écart, les corrections de facturation et les exigences de
    qualité de prévision. Voir [Équilibrage J-1](equilibrage-da.md) pour le mécanisme
    financier (PRE / PMPH / PMPB) et [Facturation](facturation.md) pour les régularisations
    comptables.

## Constitution de l'écart d'un RE

Après chaque pas de règlement (30 min), RTE calcule pour chaque RE :

```text
Écart = Injections réelles − Soutirages réels − Programme déclaré (net)
```

Les **injections** sont issues des mesures directes des sites de production (télérelevés,
compteurs communicants). Les **soutirages** des sites de consommation raccordés en BT
profilés ne sont pas mesurés en temps réel — ils sont **reconstitués a posteriori** à
partir des profils types et des facteurs d'usage. C'est ce décalage temporel qui génère
la cascade de corrections S+1 → M+14.

Pour un agrégateur de **production ENR pure** (sans consommation au périmètre), l'écart
se réduit à :

```text
Écart = Injections mesurées (RP12/RP13) − Programme injection déclaré
```

et la reconstitution de la consommation profilée ne le concerne pas directement. Elle
intervient néanmoins si le périmètre d'équilibre inclut des sites de soutirage (cas mixte).

## Reconstitution des flux — calendrier

La reconstitution est un processus itératif qui affine les bilans au fil de l'arrivée
des données de mesure et de profilage :

| Échéance | Vague | Données disponibles | Impact facturation |
|---|---|---|---|
| **S+1** | Estimation anticipée | Tendance de calage Enedis (S510+) | Indicatif, non facturé |
| **M+1** | Première reconstitution | Télérelevés disponibles ; données profilées estimées | Première facture d'écarts RTE |
| **M+3** | Correction 1 | Données profilées affinées | Régularisation 1 |
| **M+6** | Correction 2 | Corrections GRD (mesures manquantes ou erronées) | Régularisation 2 |
| **M+12** | RecoTemp définitif | Reconstitution temporelle officielle | Régularisation définitive |
| **M+14** | Régularisation annuelle | Corrections finales annuelles | Solde annuel |

??? quote "Source — rte-regles-marche · RM 3 — Dispositif de Responsable d'Équilibre"
    Les échéances de reconstitution (S+1, M+1, M+3, M+6, M+12, M+14) et leurs contenus
    sont définis au chapitre D du RM 3 (calendrier des flux bilans).

La facture mensuelle d'écarts émise par RTE s'appuie sur les données **M+1** ; les
corrections ultérieures font l'objet de **régularisations comptables** —
voir [Facturation](facturation.md).

## Flux Enedis de bilan et de reconstitution

Ces flux alimentent le calcul des écarts. L'agrégateur y souscrit via la
[Plateforme Services aux RE](gestion-perimetre.md#plateforme-services-aux-re).

### Bilans de périmètre

| Flux | Contenu | Calendrier |
|---|---|---|
| **S501** | Bilan global de consommation du périmètre RE | S+1, M+1, M+3, M+6, M+12, M+14 |
| **S510+** | Bilan Écarts avec tendance de calage (anticipé, avant RecoTemp officielle) | S+1 |
| **S511** | Bilan RecoTemp anticipé (réconciliation temporelle avant échéance officielle) | M+1 anticipé |
| **S502-S503** | Bilans détaillés par sous-profil | Mêmes échéances que S501 |
| **S505** | Bilans détaillés par sous-profil et par fournisseur/acheteur | Mêmes échéances |
| **S515** | Bilans RecoTemp anticipés — détail sous-profil × fournisseur | M+1 anticipé |
| **S507** | Périmètre Enedis du RE (liste des sites avec profil et puissance souscrite) | Mensuel |

Les bouquets **BQBA** (bilans agrégés) et **BQBD** (bilans détaillés) permettent de
souscrire plusieurs flux en un abonnement unique à facturation trimestrielle.

### Facteurs d'usage (consommation profilée)

Utilisés pour le calcul des soutirages des sites BT profilés. Peu pertinents pour un
agrégateur de production pure ; nécessaires dès qu'il y a des sites de consommation au
périmètre.

| Flux | Contenu |
|---|---|
| **S509** | Facteurs d'usage agrégés par sous-profil (au périmètre RE) |
| **S518** | Facteurs d'usage unitaires des sites profilés |

### Courbes de charge (consommation télérelevée)

| Flux | Contenu | Cadence |
|---|---|---|
| **S521** | Courbes de charge des sites télérelevés agrégées par fournisseur/acheteur | — |
| **R18** | Courbe de mesure de consommation | Mensuelle |
| **R19** | Courbe de mesure de consommation | Hebdomadaire |

### Données système et marché

| Flux | Contenu |
|---|---|
| **S570** | Données ARENH (droits par fournisseur — valeur historique depuis fin 2025) |
| **S705-S706** | Courbe de température nationale et régionale |
| **S709** | Coefficients de profils dynamiques (J+1 et semaine S+1) |

Source : [Prestations Enedis RE](../../sources/enedis-prestations-re.md) ·
[RM 3 — Responsable d'équilibre](../../sources/rte-regles-marche.md).

## Lien avec la prévision court terme

La qualité de la prévision J-1 détermine directement l'écart M+1 (première facture).
Mais la réalisation finale (M+12/M+14) peut s'en écarter si les données profilées de
la consommation au périmètre sont corrigées. Pour la production ENR pure, l'écart
définitif est essentiellement déterminé par l'erreur de prévision météo — les corrections
de reconstitution sont marginales.

Voir aussi :
[Prévisions court terme](previsions-court-terme.md) ·
[Équilibrage J-1 — Règlement des écarts](equilibrage-da.md#règlement-des-écarts-re) ·
[Facturation](facturation.md).
