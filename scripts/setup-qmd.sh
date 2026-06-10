#!/usr/bin/env bash
set -euo pipefail

# Enregistre les collections QMD pour electricity-kb.
# À exécuter une fois par machine, depuis la racine du repo.

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"

echo "→ Enregistrement des collections QMD..."

qmd collection add "$REPO_ROOT/docs" --name kb
qmd collection add "$REPO_ROOT/sources" --name sources

echo "→ Ajout des contextes QMD..."

qmd context add qmd://kb \
  "Base de connaissances sur le marché de l'électricité français. \
Sections : agrégation de production ENR (valorisation — OA, complément de rémunération, \
autoconsommation, marché, mécanisme de capacité, services système ; obligations — cadre \
contractuel RP/RE, arrêts prix négatifs, programmation, participation au mécanisme \
d'ajustement ; processus — développement commercial, pricing, gestion de périmètre, \
prévisions court terme, équilibrage J-1/IJ, dépôt et activations MA, facturation, marge), \
fourniture aux clients professionnels (contrats, TURPE HTA-BT, TRV, obligations \
réglementaires), référentiel (entités du secteur, glossaire), \
sources (règles de marché RTE, délibérations CRE, Enedis). \
Public : professionnels du secteur (agrégateurs, fournisseurs, RE)."

qmd context add qmd://sources \
  "Sources documentaires : pages web archivées (portail services RTE, délibérations CRE, \
catalogue opendata Enedis, Légifrance, dispositif CEE), documents de référence convertis \
(Règles de Marché RTE RM 0-6 et RR-RC, TURPE 7 HTA-BT, catalogue prestations Enedis RE, \
guide bonnes pratiques CRE)."

echo ""
echo "✓ Collections et contextes QMD enregistrés."
echo ""
echo "Prochaines étapes :"
echo "  qmd status"
echo "  qmd update"
