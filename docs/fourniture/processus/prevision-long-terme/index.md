# Prévision long terme

Produire la **consommation prévisionnelle horaire, par scénario**, pour chaque client / offre,
sur l'horizon de couverture (avant J-1). Cette prévision alimente le
[pricing](../pricing/index.md) (briques de coûts, primes de risque) et la
[couverture](../couverture/index.md) (volume et forme à couvrir). La prévision court terme
relève de la [prévision J-1](../prevision-da/index.md).

Entrées :

- historique de consommation (par client, ou segment comparable si client nouveau) ;
- conditions de flexibilité du périmètre (tunnel de tolérance, multi-sites) ;
- scénarios de prix, de température et d'ensoleillement.

Sorties :

- consommation prévisionnelle horaire par scénario → [pricing](../pricing/index.md) et
  [couverture](../couverture/index.md).

---

## Déroulement

```mermaid
flowchart TD
  HIST[(Historique de<br/>consommation)] --> MOD
  METEO[(Variables explicatives<br/>météo / calendrier)] --> MOD["2 · Modèle<br/>thermosensible"]
  MOD --> SIM
  SCEN[(Scénarios prix /<br/>température / ensol.)] --> SIM["3 · Simulation<br/>par scénario"]
  SIM --> OUT[/"Conso horaire<br/>par scénario"/]
  OUT --> PX["Pricing"]
  OUT --> COUV["Couverture"]
```

### 1. Constituer l'historique

Rassembler les courbes de charge ou index historiques du client (ou d'un segment comparable
pour un client nouveau) et les variables explicatives associées : température, ensoleillement,
calendrier (jours ouvrés, saisons).

### 2. Estimer le modèle de consommation

!!! abstract "Dérivation — modèle de consommation thermosensible (méthodologie interne)"
    Méthode raisonnée (math + logique), sans source externe ; prémisses sourcées ci-dessous.
    L'exception ne couvre que le raisonnement, pas les faits marché.

    **Prémisses sourcées.**

    - Pour la couverture moyen/long terme, les consommations thermosensibles se prévoient sous
      **hypothèse de température normale**.

        ??? quote "Source — cre-deliberations · Délibération n°2025-246 — Critère en couverture"
            > Les consommations prévisionnelles thermosensibles considérées devront retenir
            > l'hypothèse d'une température normale, conformément à la pratique des fournisseurs
            > pour la couverture de moyen/long terme.

    **Hypothèses.**

    - La consommation horaire se décompose en une part **non thermosensible** (usages, calendrier)
      et une part **thermosensible** approximativement linéaire en l'écart de température aux
      seuils de chauffage / climatisation.
    - Les aléas (météo, prix) sont décrits par un jeu de scénarios.

    **Dérivation.**

    1. Estimer sur l'historique `c(t) = b(t) + Σ_k g_k · (T(t) − θ_k)_+ + ε(t)`, où `b(t)` est la
       part calendaire/usages, `g_k` les gradients thermiques et `θ_k` les seuils — par régression.
    2. Pour chaque scénario météo `s`, simuler la courbe horaire `c_s(t)` ; pour la couverture,
       centrer la composante thermosensible sur la **normale climatique** (température normale).
    3. La dispersion des `c_s(t)` fournit la matière au dimensionnement de la
       [couverture](../couverture/index.md) (risque volume = dispersion de `Σ_t c_s(t)` ; risque
       forme = dispersion du profil) et au calibrage des primes de risque.

### 3. Simuler la consommation par scénario

Pour chaque scénario de température / ensoleillement / prix, dérouler le modèle et produire la
**courbe de consommation horaire** correspondante. Conserver l'ensemble des scénarios (et non la
seule moyenne) : c'est leur dispersion qui dimensionne la couverture et les primes.

### 4. Transmettre et encadrer

Transmettre la consommation horaire par scénario au [pricing](../pricing/index.md) et à la
[couverture](../couverture/index.md). Encadrer la consommation contractuelle par un **tunnel de
tolérance** pour borner le risque volume (voir
[Pricing](../pricing/index.md#primes-de-risque)).
