# Prévisions court terme

Prévision de la production injectée à l'horizon J-1 et infrajournalier, par filière, à
partir de données météo et de courbes de puissance. La qualité de la prévision détermine
directement le coût d'écart porté par le RE.

Périmètre : ce processus produit la **prévision de production** qui alimente l'équilibrage
et le dépôt d'offres. Il ne couvre pas la transmission des programmes (voir
[Équilibrage J-1](equilibrage-da.md)) ni la prévision de consommation des sites profilés
(traitée via les facteurs d'usage en [Gestion de périmètre](gestion-perimetre.md)).

Entrées :

- Prévisions météo (vent, ensoleillement, débits, température).
- Caractéristiques techniques des installations (courbe de puissance, capacité installée).
- Historiques de production (flux RP09/RP12/RP13 — voir
  [Gestion de périmètre](gestion-perimetre.md#données-de-mesure-production)).

Sorties :

- Chroniques de production prévisionnelle par EDP, au pas du programme (5/15/30 min), pour
  l'[équilibrage J-1](equilibrage-da.md) et l'[infrajournalier](equilibrage-ij.md).

## Déroulement

1. **Collecter** les prévisions météo et les actualiser à chaque échéance (J-1, puis
   guichets intrajournaliers).
2. **Appliquer** le modèle de conversion par filière (courbe de puissance éolien, modèle PV
   en fonction de l'irradiance, modèle hydraulique fil de l'eau selon les débits).
3. **Agréger** au périmètre de chaque EDP et au périmètre d'équilibre global.
4. **Diffuser** la prévision vers l'[équilibrage J-1](equilibrage-da.md), l'infrajournalier
   et le [dépôt d'offres MA](depot-offres-ma.md).
5. **Mesurer** l'erreur de prévision a posteriori (vs mesures RP12/RP13) et réentraîner les
   modèles.

!!! info "Méthodologie raisonnée"
    Le choix des modèles de prévision (conversion météo → puissance, agrégation de
    portefeuille, correction de biais) relève d'une méthode interne (statistique +
    physique des installations). Les **faits** mobilisés — disponibilité et cadence des
    flux de mesure, résolution des programmes — sont sourcés en
    [Gestion de périmètre](gestion-perimetre.md),
    [Calcul des écarts](calcul-des-ecarts.md) et
    [Programmation](../obligations/programmation.md).

L'enjeu économique de la prévision (coût d'écart) est détaillé en
[Équilibrage J-1](equilibrage-da.md) et [Pricing](pricing.md).
