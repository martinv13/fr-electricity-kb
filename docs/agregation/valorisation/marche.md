# Marché

Valorisation de la production **sans soutien public** : l'énergie est vendue en totalité
sur les marchés de gros (day-ahead, infrajournalier, gré-à-gré à terme). L'agrégateur
prend en charge l'intégralité de la valorisation marchande et le producteur est pleinement
exposé au risque prix.

Périmètre : cette page décrit le **régime de revenu** marchand. Les processus de vente
détaillés sont en [Équilibrage J-1](../processus/equilibrage-da.md) (vente day-ahead) et
[Équilibrage infrajournalier](../processus/equilibrage-ij.md) ; la couverture à terme et
le risque prix relèvent du [Pilotage & marge](../processus/pilotage-marge.md).

## Canaux de vente

- **Day-ahead (EPEX Day Ahead)** : vente de la production prévue J-1, guichet unique.
- **Infrajournalier** : réajustement des positions au fil de l'eau, au plus près du temps
  réel, pour suivre l'actualisation des prévisions de production.
- **Gré-à-gré à terme (OTC, bourses)** : contrats de couverture pour sécuriser un prix sur
  une partie du volume (PPA, blocs forward).

!!! warning "Source à vérifier — Organisation des marchés day-ahead et infrajournalier"
    Fonctionnement des guichets EPEX, horaires de fermeture et règles de cotation à
    sourcer (fait de marché).

    ??? note "Pistes de sources"
        - **RTE — Applications de marché** (`rte-offres-service/applications-marches`).
        - **EPEX Spot** — règles des marchés day-ahead et intraday.

## Exposition au risque

Le producteur en régime marchand supporte le **risque prix** plein (pas de prime de
soutien) en plus du **risque volume/forme** (aléa de production). L'agrégateur peut
atténuer le risque prix via la couverture à terme et capter de la valeur infrajournalière,
mais ne peut éliminer l'exposition résiduelle.

Voir aussi : [Complément de rémunération](complement-remuneration.md) (régime avec prime de
soutien) · [Mécanisme de capacité](mecanisme-capacite.md) et
[Services système](services-systeme.md) (revenus complémentaires).
