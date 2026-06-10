# Portail des offres de service RTE

| Champ | Valeur |
|---|---|
| **Type** | Pages web scrappées (collection) |
| **Émetteur** | RTE |
| **URL officielle** | [services-rte.com — Offres de service](https://www.services-rte.com/fr/decouvrez-nos-offres-de-service.html) |
| **Fichier local** | `sources/rte-offres-service/md/` |
| **Version / date** | Scraping du 2026-05-29 |
| **Cadence de mise à jour** | Trimestrielle |
| **ID dans sources.yml** | `rte-offres-service` |

## Périmètre

Le portail services-rte.com est la plateforme de RTE destinée aux acteurs de marché
raccordés au RPT (producteurs, consommateurs, responsables d'équilibre, acteurs d'ajustement,
fournisseurs de services système…). Il décrit l'ensemble des offres de service de RTE :
accès aux marchés, programmation, données, facturation, raccordement, qualité, mécanismes
réglementaires.

La collection scrappée compte **71 pages** organisées autour d'une page d'index
(`sources/rte-offres-service/md/offres-de-service.md`) et 70 pages thématiques.

## Pages détaillées (périmètre KB)

Les pages pertinentes pour nos sujets (fourniture, agrégation ENR, flexibilités) font
l'objet de sous-pages dédiées. Les pages hors périmètre (CART, TURPE, comptage HTB,
qualité de tension, raccordement RPT) ne sont pas détaillées.

### Marchés et équilibre

| Page | Sujet |
|---|---|
| [Panorama des mécanismes de marché](panorama-mecanismes-marche.md) | Vue d'ensemble des mécanismes + dates pivot des règles de marché |
| [Devenir responsable d'équilibre](devenir-responsable-dequilibre.md) | Qualité RE : accord de participation, garantie bancaire, frais, services |
| [Programmer vos puissances actives](programmer-puissances-actives.md) | Qualité RP : programme d'appel, TOPASE/GIPSE, obligations |
| [Applications marchés](applications-marches.md) | Catalogue SI RTE : TOPASE, TAO, BOB, GIPSE, RACOON, REGA… |
| [Participer au mécanisme d'ajustement](mecanisme-ajustement.md) | Qualité EDA : offres d'ajustement, qualification, valorisation |
| [AO Réserves Rapide et Complémentaire](ao-reserves-rapide-complementaire.md) | AO RR-RC : produits SPE0/SPE, appels d'offres périodiques et journaliers, prérequis |
| [Accéder aux interconnexions](accedez-aux-interconnexions.md) | Allocations implicites/explicites, nomination, RM 6 |
| [Dispositif ARENH](arenh.md) | Accès Régulé à l'Électricité Nucléaire Historique — terminé fin 2025 |

### Flexibilités et services système

| Page | Sujet |
|---|---|
| [Valoriser vos flexibilités](valorisez-vos-flexibilites.md) | Vue d'ensemble des voies de valorisation : capacité et énergie |
| [NEBCO](nebco.md) | Agrément OE, périmètre d'effacement, méthodes contrôle réalisé, versement fournisseur |
| [Services système fréquence](services-systeme-frequence.md) | FCR/aFRR : AO journaliers, RACOON, PICASSO, PFC 2026, indemnité SA |
| [Soutien flexibilités décarbonées](soutien-flexibilites-decarbonees.md) | AO AOFD : lots effacement explicite/EIF/stockage, engagements, calendrier |
| [Interruptibilité](interruptibilite.md) | AO annuel, prérequis ≥ 10 MW, interruption < 5 sec, agrément technique |
| [Flexibilités congestions réseau](flexibilites-gestion-congestions.md) | AO expérimentaux stockage/effacement pour gestion des congestions (zone Perquie) |

### Mécanisme de capacité

| Page | Sujet |
|---|---|
| [Mécanisme de capacité AL 2017-2026](mecanisme-capacite-al-2017-2026.md) | Ancien mécanisme : NCC, GC, acteurs obligés, jours PP1/PP2, règlements |
| [Nouveau mécanisme de capacité PL 2026-2036](nouveau-mecanisme-capacite.md) | Nouveau design centralisé : TPC, contributeurs, enchères, cadre loi 2025 |

### Production et ENR

| Page | Sujet |
|---|---|
| [Service de décompte](service-decompte.md) | Séparation des flux OA/CR pour accéder aux marchés ; options décompte |
| [Déclarer les gisements ENR](declarer-gisements-enr.md) | Déclaration des projets ENR pour les S3REnR (confidentiel) |
| [Indemnisation limitations ENR terrestres](indemnisation-limitations-enr.md) | Processus ENE, correction périmètre RE, APIs Cassiopée |

## Pages hors périmètre (non détaillées)

Pages scrappées mais hors sujets KB (CART/TURPE, comptage HTB, qualité tension, raccordement RPT, déconnexion, travaux, ferroviaire, offshore spécifique) :

`l-essentiel-sur-votre-contrat-d-acces-au-reseau-de-transport-cart.md` ·
`comprendre-le-tarif-d-utilisation-du-reseau-turpe.md` ·
`estimer-votre-facture-d-acces-au-reseau-de-transport-d-electricite.md` ·
`acceder-aux-donnees-utilisees-pour-facturer-l-acces-au-reseau.md` ·
`les-services-lies-a-la-gestion-de-vos-factures.md` ·
`dispositif-de-compensation-des-pertes.md` ·
`se-separer-du-reseau-de-transport-pour-intervenir-sur-votre-site.md` ·
`se-deconnecter-du-rpt-avec-le-service-deconnexion.md` ·
`acceder-a-vos-donnees-de-comptage.md` ·
`acceder-a-vos-donnees-de-soutirage-et-d-injection-physiques.md` ·
`numeriser-vos-comptages-pour-ameliorer-l-acces-aux-donnees.md` ·
`mesurer-vos-flux-en-temps-reel-avec-un-transducteur.md` ·
`bornier-client-acceder-aux-impulsions-de-vos-compteurs.md` ·
`verification-contradictoire-de-l-installation-de-comptage-la-demande-du-client.md` ·
`deplacement-du-comptage-a-la-demande-du-client.md` ·
`gestion-cart-service-de-gestion-de-vos-donnees-contractuelles.md` ·
`mes-contrats-service-de-visualisation-et-de-telechargements-de-vos-contrats.md` ·
`raccorder-une-installation-au-RPT.md` ·
`raccorder-une-installation-de-production-en-mer.md` ·
`beneficier-d-une-indemnisation-off-shore.md` ·
`service-de-decompte-algorithmique-offshore.md` ·
`service-de-decompte-ferroviaire.md` ·
`plan-de-maintenance-des-liaisons-sous-marines.md` ·
`qualite-de-l-electricite-les-services-qualite-tension-et-sup-quali-2.md` ·
`qualite-de-l-electricite-les-engagements-des-cart-consommateur-et-distributeur.md` ·
`qualite-de-l-electricite-les-engagements-du-cart-producteur.md` ·
`qualite-de-l-electricite-beneficier-d-une-indemnisation-complementaire.md` ·
`comprendre-le-phenomene-des-tensions-hautes.md` ·
`comprendre-les-creux-de-tension-et-leur-incidence-sur-la-qualite-de-l-electricite.md` ·
`etre-notifie-en-cas-de-depassement-de-puissance-souscrite.md` ·
`etre-notifie-en-cas-de-depassement-d-energie-reactive.md` ·
`etre-notifie-en-cas-de-depassement-de-votre-seuil-de-consommation.md` ·
`etre-notifie-sur-incident-reseau.md` ·
`minimiser-l-impact-des-travaux-programmes-par-rte.md` ·
`seminaire-aess-assurer-ensemble-la-surete-du-systeme-electrique.md` ·
`le-bilan-surete-de-rte.md`

## Articles de la KB associés

- [Agrégation — Processus](../../agregation/processus/index.md) (programmation, devenir RE)
- [Agrégation — Obligations](../../agregation/obligations/index.md) (bureau EIC, CART)
- [Référentiel — Entités](../../referentiel/entites/index.md) (RE, RP, RTE)

## Notes de mise à jour

| Date | Version | Changement détecté |
|---|---|---|
| 2026-05-29 | Scraping initial | 71 pages archivées depuis le portail services-rte.com |
