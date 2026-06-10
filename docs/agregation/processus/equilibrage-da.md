# Équilibrage J-1

Transmission des programmes d'injection à RTE et vente day-ahead de la production prévue,
de façon à **minimiser l'écart attendu** et son coût avant le guichet J-1. Couvre le terme
J-1 ; l'affinage en cours de journée relève de l'[infrajournalier](equilibrage-ij.md).

Périmètre : ce processus réalise les actes J-1 (programme + vente day-ahead) à partir de la
[prévision court terme](previsions-court-terme.md). Il décrit aussi le **mécanisme de
règlement des écarts** (PRE) qui en fixe l'enjeu économique. L'obligation de programmation
sous-jacente est en [Programmation](../obligations/programmation.md).

Entrées :

- Prévision de production J-1 par EDP (voir
  [Prévisions court terme](previsions-court-terme.md)).
- Prix day-ahead et positions de couverture à terme existantes.

Sorties :

- Programmes d'appel transmis à RTE (TOPASE), au plus tard J-1 16h30.
- Position de vente day-ahead (EPEX) cohérente avec le programme.

## Déroulement

1. **Établir** le programme d'appel J à partir de la prévision (chroniques au pas
   5/15/30 min) et le **transmettre** via TOPASE (première version ≤ 12h30, heure limite
   16h30).
2. **Vendre** la production prévue sur le marché day-ahead (voir
   [Marché](../valorisation/marche.md)), en cohérence avec le programme déclaré.
3. **Arbitrer** le résiduel : ajuster la position de vente et le programme pour réduire
   l'écart attendu compte tenu de l'incertitude de prévision.
4. **Préparer** la main au processus [infrajournalier](equilibrage-ij.md) pour les
   actualisations en cours de journée.

## Règlement des écarts (RE)

### Calcul des écarts

Après chaque pas de règlement (30 min en France), RTE calcule l'**écart** entre les
injections réelles et le programme du RE sur son périmètre d'équilibre :

```text
Écart = Injections réelles − Programme déclaré
```

Un écart positif signifie une surproduction par rapport au programme ; un écart négatif,
une sous-production (cas fréquent pour l'éolien lors d'une chute de vent imprévue).

### Prix de Règlement des Écarts (PRE)

Le PRE est calculé à partir des **prix moyens pondérés** des activations du mécanisme
d'ajustement sur le pas considéré :

- **PMPH** (Prix Moyen Pondéré à la Hausse) : prix des offres à la hausse activées par RTE
  pour rééquilibrer le système.
- **PMPB** (Prix Moyen Pondéré à la Baisse) : prix des offres à la baisse activées.

Le PRE appliqué dépend du sens de l'écart et de la **tendance du système** :

| Tendance système | Écart RE | Prix appliqué | Effet |
|---|---|---|---|
| Hausse (sous-équilibre) | Négatif (sous-prod.) | PMPH | Pénalisant |
| Hausse (sous-équilibre) | Positif (sur-prod.) | PMPB ou PMPH selon formule | Moins pénalisant |
| Baisse (sur-équilibre) | Positif (sur-prod.) | PMPB | Pénalisant |
| Baisse (sur-équilibre) | Négatif (sous-prod.) | PMPB ou PMPH selon formule | Moins pénalisant |

Un écart **aggravant** (même sens que le déséquilibre du système) est toujours plus coûteux
qu'un écart **mitigant**. Pour la production ENR avec aléas météo, les écarts sont
statistiquement des deux sens ; le coût net dépend des corrélations entre les erreurs de
prévision et la tendance du système.

### Facturation et frais de gestion

RTE émet une facturation mensuelle du règlement des écarts. Des **frais de gestion**
s'ajoutent indépendamment du signe de l'écart :

- 77 €/mois par transaction d'import/export de périmètre.
- 7,5 € par programme d'échange de blocs validé.

Le traitement comptable de ces factures est détaillé en [Facturation](facturation.md).

Source : [RM 1 — Programmation](../../sources/rte-regles-marche.md) ·
[RM 3 — Responsable d'équilibre](../../sources/rte-regles-marche.md).
