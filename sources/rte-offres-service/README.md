# Offres de service RTE

| Champ | Valeur |
|---|---|
| Type | web (pages dynamiques JS) |
| Émetteur | RTE |
| URL racine | https://www.services-rte.com/fr/decouvrez-nos-offres-de-service.html |
| Cadence | trimestrielle |
| Topic | fourniture, agrégation |

## Description

Portail des offres de service RTE, accessible aux acteurs raccordés au réseau de
transport. Couvre les mécanismes de marché (RE, RP, EDA, RR-RC, interconnexions, ARENH),
les flexibilités (NEBCO, FCR/aFRR, AOFD, interruptibilité, congestions), le mécanisme de
capacité (AL 2017-2026 et PL 2026-2036), et la production ENR (service de décompte,
gisements, indemnisation limitations).

Les fichiers scrappés sont dans `md/` — une page par offre de service.

## Cartographie des fiches

**Pattern P3 sélectif** : portail à documents nombreux et autonomes → sous-dossier
`docs/sources/rte-offres-service/` avec `index.md` + une fiche par page **retenue** (slug
court, mappé au `md/` via le champ « Fichier local » de chaque fiche). **19 pages sur 71**
sont fichées (le périmètre KB : marchés/équilibre, flexibilités, capacité, production ENR) ;
les **52 autres** restent dans `md/` mais **hors périmètre KB** (CART, TURPE, comptage HTB,
qualité tension, raccordement RPT) — ne pas créer de fiche sans décision explicite d'élargir
le périmètre.

| Fiche `docs/sources/rte-offres-service/` | Source `md/` |
|---|---|
| `index.md` | (catalogue) |
| `panorama-mecanismes-marche.md` | `panorama-des-mecanismes-de-marche-geres-par-rte.md` |
| `devenir-responsable-dequilibre.md` | `devenir-responsable-dequilibre.md` |
| `programmer-puissances-actives.md` | `programmer-vos-puissances-actives.md` |
| `applications-marches.md` | `applications-marches.md` |
| `mecanisme-ajustement.md` | `participer-au-mecanisme-d-ajustement.md` |
| `ao-reserves-rapide-complementaire.md` | `repondre-a-lappel-doffres-reserv.md` |
| `accedez-aux-interconnexions.md` | `accedez-aux-interconnexions.md` |
| `arenh.md` | `consulter-le-dispositif-arenh.md` |
| `valorisez-vos-flexibilites.md` | `valorisez-vos-flexibilites.md` |
| `nebco.md` | `Valoriser-des-modulations-de-consommation-sur-le-marché-avec-le-mécanisme-nebco.md` |
| `services-systeme-frequence.md` | `fournir-des-services-systeme-frequence.md` |
| `soutien-flexibilites-decarbonees.md` | `beneficiez-d-un-soutien-aux-effacements.md` |
| `interruptibilite.md` | `l-appel-d-offres-interruptibilite.md` |
| `flexibilites-gestion-congestions.md` | `flexibilites-valorisez-vos-services-pour-la-gestion-des-congestions-reseau.md` |
| `mecanisme-capacite-al-2017-2026.md` | `mecanisme-de-capacite-AL-2017-2026.md` |
| `nouveau-mecanisme-capacite.md` | `participer-au-nouveau-mecanisme-de-capacite.md` |
| `service-decompte.md` | `service-de-decompte-differencier-les-flux-d-energie-pour-acceder-aux-marches.md` |
| `declarer-gisements-enr.md` | `declarer-et-consulter-les-gisements-d-enr.md` |
| `indemnisation-limitations-enr.md` | `indemnisation-des-limitations-d-enr-terrestres.md` |

## Instructions de mise à jour

Le site est dynamique (JS) — utiliser le script dédié :

```bash
uv run python scripts/scrape_rte_offres.py
```

Ce script génère `md/offres-de-service.md` (index) et une page par sous-offre dans `md/`.

**Stratégie de scraping (automatique) :**
- **Nouvelle page** (absente de `md/`) → scrapée systématiquement.
- **Page existante dans le périmètre KB** (présente dans la cartographie ci-dessus) → re-scrapée.
- **Page existante hors périmètre KB** → ignorée (pas de re-scraping inutile).

Le périmètre est lu depuis les fiches `docs/sources/rte-offres-service/*.md`
(champ « Fichier local »). Pour ajouter une page au périmètre, créer la fiche
correspondante ; elle sera automatiquement re-scrapée à la prochaine exécution.

**Après scraping :**
1. Comparer chaque fichier `md/` mis à jour avec sa version précédente (git diff).
2. **Changement mineur** (reformulation, mise en forme) : mettre à jour
   silencieusement le champ `scraped_date` dans le frontmatter.
3. **Changement de fond** (nouveau contenu, tarifs, dates pivot, prérequis modifiés) :
   mettre à jour la fiche `docs/sources/rte-offres-service/<slug>.md` correspondante.
4. **Nouvelle page dans le périmètre** : créer la fiche `docs/sources/rte-offres-service/`
   et l'enregistrer dans `docs/sources/rte-offres-service/index.md`.
5. **Page disparue** : supprimer la fiche et nettoyer les liens.

**Changement majeur** (refonte complète d'une page) : sauvegarder l'ancienne version
sous `md/<slug>-YYYY-MM-DD.md` avant d'écraser.
