# Gestion de périmètre

Gestion du périmètre d'équilibre de l'agrégateur : entrées et sorties de sites,
déclarations auprès de RTE et des GRD, et accès aux données de mesure de production.

Périmètre : ce processus maintient le **périmètre** (qui est dedans, déclaré où) et
récupère les **données de mesure** servant à la prévision et à la facturation. Il ne
couvre pas la construction des programmes (voir [Équilibrage J-1](equilibrage-da.md)) ni
les conditions d'accès RP/RE (voir [Cadre contractuel](../obligations/cadre-contractuel.md)).
Le mécanisme de calcul des écarts et la reconstitution des flux sont décrits en
[Calcul des écarts](calcul-des-ecarts.md).

Entrées :

- Dossier d'onboarding d'un site (issu du
  [développement commercial](developpement-commercial.md)).
- Flux de mesure de production transmis par Enedis (RP09/RP12/RP13).

Sorties :

- Périmètre d'équilibre à jour déclaré à RTE et aux GRD.
- Données de production alimentant les [prévisions court terme](previsions-court-terme.md)
  et la [facturation](facturation.md).

## Déroulement — entrée / sortie de site

1. **Déclarer** les éléments du périmètre d'équilibre à RTE (annexe 3.A5 du RM 3) et au GRD
   via le contrat GRD-RE (annexes 3.AA du RM 3).
2. **Rattacher** le site au périmètre (code EIC, point de raccordement) et souscrire les
   flux de données nécessaires.
3. **Suivre** les mouvements mensuels (flux PRE01 : liste des CARD-S présents au périmètre
   RE le mois suivant).
4. **Retirer** un site en fin de contrat : désinscription du périmètre et clôture des flux.

## Plateforme Services aux RE

Enedis met à disposition des RE une **plateforme Services aux RE** donnant accès aux jeux
de données de leur périmètre et au périmètre global Enedis.

| Niveau | Contenu | Tarif |
|---|---|---|
| **Périmètre Enedis** (hors Tendance) | Courbes agrégées nationales, facteurs d'usage, statistiques, indicateurs qualité | Non facturé |
| **Périmètre RE + Tendance de calage** | Idem + données propres au périmètre RE + tendance de calage | 213 à 1 280 €/mois selon taille |

La **tendance de calage** est un indicateur avancé en S+1 permettant au RE d'affiner sa
prévision d'écart avant la reconstitution définitive (voir
[Calcul des écarts](calcul-des-ecarts.md#reconstitution-des-flux--calendrier)).

??? quote "Source — enedis-prestations-re · Catalogue des prestations RE"
    > Accès plateforme (+ Tendance de calage) : idem + tendance de calage au périmètre
    > Enedis + jeux de données périmètre RE — Facturée, 213 à 1 280 €/mois selon taille
    > portefeuille (≤100k / ≤1M / >1M sites).

## Données de mesure production

Ces flux alimentent directement la [prévision court terme](previsions-court-terme.md)
et la [facturation](facturation.md) via la comparaison au programme déclaré.

| Flux | Contenu | Cadence |
|---|---|---|
| **RP09** | Énergie de production des sites d'injection au périmètre RE | Mensuelle |
| **RP12** | Courbe de mesure de production | Mensuelle |
| **RP13** | Courbe de mesure de production | Hebdomadaire |

RP13 (hebdomadaire) est particulièrement utile pour le suivi en cours de mois et la
détection précoce des écarts par rapport aux prévisions.

Source : [Prestations Enedis RE](../../sources/enedis-prestations-re.md) ·
[RM 3 — Responsable d'équilibre](../../sources/rte-regles-marche.md).

Voir aussi : [Calcul des écarts](calcul-des-ecarts.md) (flux de bilan S501/S510+,
reconstitution S+1 → M+14) · [Facturation](facturation.md).
