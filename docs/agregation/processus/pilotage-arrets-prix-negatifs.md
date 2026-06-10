# Pilotage des arrêts prix négatifs

Détection des périodes de prix négatifs, décision d'arrêt et exécution sur les
installations concernées, puis reprise de production. Met en œuvre l'obligation décrite en
[Arrêts en prix négatifs](../obligations/arrets-prix-negatifs.md).

Périmètre : ce processus exécute les arrêts liés au **signal prix** (marché). Il ne couvre
pas les limitations ordonnées par le gestionnaire de réseau pour congestion (signal
technique, régime d'indemnisation distinct).

Entrées :

- Prix spot J-1 et prévisions de prix infrajournaliers.
- Liste des installations sous soutien soumises à l'obligation d'arrêt.

Sorties :

- Consignes d'arrêt / de reprise transmises aux installations.
- Programmes d'injection mis à jour (production nulle sur les pas arrêtés).

## Déroulement

1. **Détecter** les pas horaires à prix négatif (J-1 après fixing day-ahead, puis veille
   intraday).
2. **Vérifier** l'assujettissement de chaque installation (seuil de puissance, régime de
   soutien, génération de contrat) — voir
   [Arrêts en prix négatifs](../obligations/arrets-prix-negatifs.md).
3. **Décider** l'arrêt sur les pas concernés et **transmettre** la consigne aux
   installations (ou au système de pilotage).
4. **Recaler** le programme d'appel (injection nulle) dans TOPASE — voir
   [Équilibrage infrajournalier](equilibrage-ij.md).
5. **Reprendre** la production dès le retour à un prix positif et tracer les arrêts pour la
   [facturation](facturation.md) (non-rémunération de la prime sur ces pas).

!!! warning "Source à vérifier — Règles opérationnelles d'arrêt (seuil, durée, reprise)"
    Conditions précises de déclenchement et de reprise à sourcer (fait réglementaire) —
    voir les pistes en [Arrêts en prix négatifs](../obligations/arrets-prix-negatifs.md).

    ??? note "Pistes de sources"
        - **Loi APER (2023)** et décrets d'application.
        - **Arrêtés tarifaires OA/CR** (clauses heures à prix négatifs).

Voir aussi :
[Complément de rémunération](../valorisation/complement-remuneration.md#prime-en-période-de-prix-négatifs).
