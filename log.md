# Log opérationnel

Format des entrées : `## [YYYY-MM-DD] type | description`
Types : `ingest` · `lint` · `query→wiki` · `update`

---

## [2026-06-09] lint | 8 problèmes — 1 corrigé directement (.pages legifrance-code-energie), 7 signalés (orphelin dev/, 4×TODO facturation, ARENH obsolete sans remplace_par, ARENH a-verifier, backlog EPEX/NEBEF/déséquilibre)
## [2026-06-09] update | mécanisme de capacité PL 2026-2036 — obligations/index.md (Contributeur, déclaration D.1.2, périmètre D.1.4.1), briques-de-couts/index.md (Quote-Part I.3-I.4.1), changelog 2026 (arrêté 2026-03-22)
## [2026-06-09] ingest | legifrance-code-energie — arrêté du 18 mars 2026 fixant les règles du mécanisme de capacité (JO 2026-03-22, 205 p.) ; source convertie P2 → P3
## [2026-06-08] update | fiscalité électricité — TICFE → accise, TVA 20 % unifiée, CTA 15 %, tarifs réduits accise (briques-de-couts, facturation, changelog)
## [2026-06-08] ingest | ecologie-gouv/guide-fiscalite-energies — guide annuel PDF 2026 (38 p., tarifs accise électricité) ajouté à la source groupée ecologie-gouv
## [2026-06-08] ingest | ecologie-gouv/fiscalite-energies — regroupement sources ecologie.gouv.fr (CEE + fiscalité énergies) en pattern P3
## [2026-06-08] update | Audit sourcing facturation : 5 TODO: source ajoutés, citation TURPE 7 corrigée, TICFE/TVA simplifiés, source bimestrielle ajoutée
## [2026-05-29] lint | 5 problèmes corrigés directement (docs/index.md, 2 sources manquantes, 1 lien cassé, 2 ancres MkDocs)
## [2026-05-29] update | Fourniture (entités, obligations, processus GRD/marché) + agrégation (GRD, modèle économique)
## [2026-05-29] ingest | CRE TURPE 7 HTA-BT (délibération 2025-40, 271 p.) — indexé références
## [2026-05-31] ingest | cre-deliberations — catalogue scrappé (25 entrées, avr-mai 2026) + 3 délibérations intégrées : n°2026-69 (TRVE/OM principes directeurs), n°2026-93 (expérimentation TRVE 6kVA), n°2026-91 (méca. capacité dérogations PPI)
## [2026-05-29] ingest | Enedis catalogue prestations RE — 28 fiches v2025-08-01 indexées références
## [2026-05-29] ingest | Enedis opendata — catalogue 117 jeux de données indexé QMD scraped
## [2026-05-29] ingest | CRE guide bonnes pratiques contractuelles (PDF 2023) — indexé références
## [2026-05-29] update | Sources : résumés RM par chapitre, page offres de service RTE (71 pages)
## [2026-05-29] update | Agrégation : refonte vers production ENR — RP/RE, programmation, règlement des écarts
## [2026-05-29] update | Agrégation : entités, obligations réglementaires, processus GRT (MA, NEBCO, FCR/aFRR)

## [2026-05-29] lint | 30 problèmes détectés — voir lint-report-2026-05-29.md
## [2026-05-29] lint | 4 descriptions courtes corrigées — 15 concepts fréquents sans page dédiée signalés
## [2026-05-30] update | Sources rte-offres-service : index global + 19 sous-pages détaillées (marchés, flexibilités, ENR, méca. capacité)
## [2026-05-30] ingest | ecologie-gouv-cee — Dispositif CEE (page ministère, P1-P5, obligés, PNCEE)
## [2026-05-30] update | fourniture/obligations-reglementaires — CEE enrichi (P5, kWh cumac, 3 voies, pénalité) + mécanisme de capacité (AO et nouveau) ajouté
## [2026-05-30] ingest | legifrance-code-energie — structure Livre I scrappée (partiel, page trop longue)
## [2026-05-30] ingest | cre-deliberations — stub créé (page dynamique, scraping manuel requis)
## [2026-05-30] ingest | rte-regles-marche — RM0 V2, RM1 V02, RM3 V02 (2026-01-01) téléchargés, convertis et réindexés
## [2026-05-30] ingest | enedis-prestations-re — re-upload détecté, reconverti, contenu inchangé (toujours v2025-08-01)
## [2026-05-30] lint | 5 problèmes — 2 corrigés (versions RM V01→V02 dans obligations agrégation, hook git push corrigé), 3 signalés (4 stubs, cre-deliberations non scrappable, légifrance partiel)
## [2026-05-30] update | agregation/processus/grt — 96 guichets IJ (PR5, 2026-01-28) · agregation/obligations — Dépôt de Liquidités RE (RM3 V02)
## [2026-05-30] ingest | rte-regles-marche/rm-rr-rc — V6 (2026-04-01) téléchargé, converti et réindexé ; résumé source mis à jour (AOP, SPE Baisse RT17, fin RC RT20)

## [2026-05-28] update | Initialisation du repository

## [2026-06-02] ingest | enedis-documentation/enedis-mop-cf-040e — Contrat GRD-RE V1 (15/09/2025, extraction PyMuPDF, à reconvertir Mistral)

## [2026-06-02] update | Correctifs conversion Mistral OCR — table_format=None (tableaux inline), plafond h6 sur titres numérotés, --inplace dans fix_rm_md.py ; 94 h7+ corrigés dans rte-regles-marche

## [2026-06-03] update | fourniture — briques-de-couts rédigée ; consolidation offres/pricing/couverture (déduplication, en-tête couverture corrigé) ; prevision-da, prevision-long-terme, equilibrage-da remplies (sourçable RTE) ; citations ajoutées (offres, facturation, gestion-perimetre) ; navigation .pages + processus/index.md corrigés (grt/grd→gestion-perimetre, ajout pages process)

## [2026-06-03] lint | 16 problèmes — 12 corrigés (back-links anciens chemins fourniture, build --strict OK), 4 signalés (TODO source méthodologie prévision/équilibrage/SGE) + 1 source manquante (Règlement CACM)
## [2026-06-03] update | Plugin MkDocs sequence diagrams : 3 diagrammes ajoutés (gestion-perimetre : entrée PDL + résiliation ; facturation : cycle de facturation)
## [2026-06-03] update | Plugin MkDocs sequence diagrams : fix overflow — un <text> SVG par data item, hauteur proportionnelle au nombre d'items
## [2026-06-04] update | fourniture/processus — refonte : vue macro (cartographie d'ensemble) dans index.md ; 3 nouvelles pages (developpement-commercial BPMN, risques-financiers, pilotage-marge) ; DFD ajoutés (pricing, prevision-long-terme, couverture, prevision-da) ; section déclarations RTE achats bilatéraux + risques financiers (couverture) ; .pages réordonné
## [2026-06-04] lint | refonte processus — 1 corrigé (ancre titre &→et), 13 TODO source signalés, build --strict OK
## [2026-06-04] update | processus — sourcing qmd : NEB/PEB (couverture) et Garantie Financière du RE envers RTE (risques-financiers) sourcés depuis rte-regles-marche RM 3 ; 2 TODO remplacés par citations (13→12)
## [2026-06-04] update | process validité/supersession des sources : front-matter de validité dans les fiches docs/sources (statut, date_publication, remplace/remplace_par, validite), check #12 du linter, gabarit + skill add-source + convention CLAUDE.md ; exemple capacité annoté (CRE guide §capacité obsolète → nouveau mécanisme PL 2026-2036) et pages briques-de-couts/couverture réconciliées
## [2026-06-04] update | cre-deliberations migré en layout P3 (sous-dossier docs/sources/cre-deliberations/ + index.md + .pages, slugs alignés sur md/) ; liens entrants, catalogue sources/index.md, README et .pages mis à jour ; build --strict OK
## [2026-06-04] update | socle déterministe d'organisation des sources : #1 correction des 23 fiches au chemin sources/scraped/ périmé → sources/<id>/md/ ; #3 règle P1/P2/P3 + tiers de résumé + section Cartographie (CLAUDE.md, _template, /add-source, /lint-kb check 7) ; #4 section « Cartographie des fiches » ajoutée aux 5 README multi-docs (cre-deliberations, rte-offres-service, legifrance, rte-regles-marche, enedis-documentation). build --strict OK.
## [2026-06-04] lint | 6 problèmes — 3 corrigés (bug check9 .pages, orphan enedis-documentation, exclusion _template), 3+ signalés (descriptions courtes DFD, sequence-demo, 12 TODO source, RM md non convertis)
## [2026-06-04] update | contenu méthodologique raisonné : convention CLAUDE.md (front-matter nature: methodologie + bloc Dérivation « prémisses sourcées · hypothèses · dérivation » + règle bornée), check 13 du linter + précision check 10 ; pilote couverture (TODO quantile reclassé en Dérivation, prémisse sourcée Profilage RM 3). build --strict OK.
## [2026-06-04] update | réécriture page couverture : périmètre recentré sur la couverture à terme (avant J-1), articulé risque volume / risque forme ; ton impératif (guide/spec, 5 étapes + DFD) ; DA/IJ, ARENH historique, NEB RE-Site et mécanisme de capacité retirés (hors périmètre) ; Dérivation refondue (base/peak, résidu → équilibrage J-1). build --strict OK.
## [2026-06-04] update | couverture v2 (corrections fond) : prix horaires × position résiduelle (c_s(t)−h(t)) ; risque volume = inconnue ordre 1, profilage démoté ordre 2 (forme intra-journalière recalée) ; produits à terme EEX/OTC (pas EPEX) ; prise en compte de la structure de prix des contrats (prix fixe/bloc à couvrir, indexé spot répercuté). build --strict OK.
## [2026-06-04] update | réécriture des pages processus internes (ton impératif + Dérivation sourcée) : prévision long terme, prévision J-1, équilibrage J-1 (blocs Dérivation, prémisses sourcées temp. normale / profilage / écarts / couplage), pilotage-marge (nature: methodologie + bandeau) ; lien cassé couverture#organisation corrigé ; pricing aligné (énergie terme+résiduel J-1, capacité=contribution). TODO source 12→7. build --strict OK.
## [2026-06-04] update | revue des pages processus opérationnelles : bug de périmètre gestion-perimetre corrigé (délais AO/marchés publics retirés de « changement de fournisseur », intro étoffée) ; reclassement des TODO opérationnels (devis, scoring, mécanique appels de marge, anomalies SGE, cartographie macro) → retirés car descriptifs opérationnels, pas des faits marché ; lien cassé hypothese-de-temperature corrigé ; ton impératif. TODO source 7→1. build --strict OK.
## [2026-06-04] lint | 0 corrigé, 3 signalés (1 TODO source couverture base/peak, orphan sequence-demo, 29 fiches sans front-matter validité) — build --strict OK, checks 7/9/12/13 verts
## [2026-06-04] update | front-matter de validité ajouté aux 29 fiches docs/sources restantes (source_id, statut, date_publication) ; ARENH marqué obsolete (dispositif terminé 31/12/2025) ; toutes les autres en-vigueur. 0 fiche sans front-matter. build --strict + markdownlint OK.
## [2026-06-04] update | alignement documentaire : CLAUDE.md (typologie sourcing fait/méthode/opérationnel, convention rédaction pages processus, note markdownlint), README.md (layout P1/P2/P3 + front-matter validité, kb-refactor, sourcing), skills qa-assistant/kb-updater/sources-updater (validité, source la plus récente en vigueur, supersession, exceptions méthode/opérationnel).
## [2026-06-05] update | couverture — TODO source comblé : définition produits base/peak (cre-guide §Marchés à terme). 0 TODO source restant.
## [2026-06-05] update | scraping toutes sources — ecologie-gouv-cee (scraped_date) ; enedis-opendata (+4 jeux pts de soutirage maille nat./rég. — mis à jour 2026-05-13) ; cre-deliberations (catalogue +4 délibérations hors périmètre : stockage Corse, gaz GRDF, compensation réseau) ; enedis-prestations-re (re-upload serveur, version inchangée v2025-08-01) ; rte-offres-service (70 pages rescrapées, +résultats AOP RRRC Q3 2026) ; rte-regles-marche (toutes versions à jour) ; legifrance (Cloudflare — manuel requis)
## [2026-06-05] lint | 1 corrigé (cross-ref obligations-reglementaires → processus GRT/GRD), 4 signalés (glossaire TOPASE/GIPSE/reconstitution-flux/PE, 3 stubs agrégation sans source, legifrance Cloudflare) — build --strict OK, 0 TODO source, checks 12/13 verts

## [2026-06-09] update | éclater briques-de-couts en 8 pages individuelles + renommage contribution mécanisme de capacité

## [2026-06-09] lint | 4 problèmes — 2 corrigés directement, 2 signalés (35 TODO:source, 1 source partiellement obsolète réconciliée)

## [2026-06-09] update | conversion 35 TODO:source → encadrés ??? warning collapsibles avec pistes de vérification (briques-de-couts)

## [2026-06-10] update | refactor agregation : entites/modele-economique/obligations-reglementaires/processus(grt,grd,marche,internes) → valorisation + obligations + processus (12) + evolutions-a-venir ; entites migrées vers referentiel ; 16 trous de source en warning visible
## [2026-06-10] refactor | gestion-perimetre : extraction du contenu reconstitution → nouvelle page calcul-des-ecarts (référence, pas processus) ; gestion-perimetre recentré sur entrée/sortie sites et données mesure production
## [2026-06-10] update | /update-kb agregation — 9 pages sourcées : R314-38 (M0), R314-35 (prix négatifs CR), L314-1 (OA), L315-1/L315-2 (autoconsommation individuelle/collective), SSY fréquence (FCR/aFRR), MA offres/activations (RM2+rte-offres-service), mécanisme capacité (AL2017-2026 + PL2026-2036) ; 13 warnings légitimes restants (arrêtés tarifaires non ingérés)
