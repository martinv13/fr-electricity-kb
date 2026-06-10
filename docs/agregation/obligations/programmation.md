# Programmation

Obligation de transmettre quotidiennement à RTE les **programmes d'injection
prévisionnels** des installations de production, via un Responsable de Programmation (RP).

Périmètre : cette page décrit **l'obligation** de programmation et ses règles. Les actes
opérationnels quotidiens (transmission J-1, actualisations) sont réalisés dans
[Équilibrage J-1](../processus/equilibrage-da.md) et
[Équilibrage infrajournalier](../processus/equilibrage-ij.md).

## Principe

Tout producteur raccordé au RPT (et les non-marginaux raccordés au RPD) doit transmettre
quotidiennement à RTE ses programmes de production prévisionnels via un **Responsable de
Programmation (RP)** (RM 1 — Dispositif de Programmation).

## Entité De Programmation (EDP)

L'EDP est l'unité élémentaire de programmation. Elle regroupe un site ou un ensemble de
sites géographiquement proches constituant un périmètre cohérent. Chaque EDP est déclarée
dans l'application **GIPSE** avant toute transmission de programme.

Un programme d'appel pour une journée J est un quintuplet de chroniques au pas 30 min,
15 min ou 5 min (résolution déclarée dans GIPSE) :

- Puissance active
- Réserve primaire à la hausse (FCR ↑)
- Réserve primaire à la baisse (FCR ↓)
- Réserve secondaire à la hausse (aFRR ↑)
- Réserve secondaire à la baisse (aFRR ↓)

Pour la production ENR sans services système, les chroniques de réserve sont à zéro. La
participation au réglage de fréquence remplit ces chroniques — voir
[Services système](../valorisation/services-systeme.md).

## Calendrier et outils

| Étape | Délai | Application RTE |
|---|---|---|
| Première version programme J | J-1 à 12h30 au plus tard | TOPASE |
| Heure limite d'accès au réseau | J-1 à 16h30 | TOPASE |
| Actualisations en intrajournalier | 96 guichets au pas 15 min, jusqu'à J 22h | TOPASE |
| Connexion au SI | Certificat PKI requis | Portail Services RTE |

L'envoi est possible dès J-7. Depuis le 28 janvier 2026 (date pivot PR5), les guichets
intrajournaliers sont passés à **96 guichets** (pas 15 min) contre 24 auparavant,
permettant d'affiner les prévisions de production plus finement dans la journée.

## Accord de participation RP

Pour devenir RP, l'agrégateur doit compléter le formulaire d'acquisition (annexe 1.A1 du
RM 1), déclarer les EDP dans GIPSE (annexe 1.A3 du RM 1) et réaliser les tests SI
préalables (TOPASE, GIPSE). Détail des conditions d'accès en
[Cadre contractuel](cadre-contractuel.md).

Source : [RM 1 — Programmation](../../sources/rte-regles-marche.md).
