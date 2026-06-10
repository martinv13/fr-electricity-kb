# Activations sur le MA

Traitement des **ordres d'activation** émis par RTE sur les offres d'ajustement retenues :
exécution de la modulation, recalage du programme et suivi de la rémunération.

Périmètre : ce processus prend la suite du [dépôt des offres MA](depot-offres-ma.md). Il ne
couvre pas la valorisation économique d'ensemble (voir
[Services système](../valorisation/services-systeme.md) et
[Pilotage & marge](pilotage-marge.md)).

Entrées :

- Ordres d'activation RTE (sens, volume, plage horaire) sur les offres déposées.
- État temps réel des installations.

Sorties :

- Modulation effective des installations conformément à l'ordre.
- Programme d'appel recalé et données d'activation pour la [facturation](facturation.md).

## Déroulement

1. **Recevoir** l'ordre d'activation de RTE et le **valider** (cohérence avec l'offre, état
   de l'installation).
2. **Exécuter** la modulation (hausse ou baisse) sur l'EDA concernée dans les délais de
   réponse requis.
3. **Recaler** le programme d'appel pour refléter l'activation — voir
   [Équilibrage infrajournalier](equilibrage-ij.md).
4. **Tracer** l'activation (volume réalisé, conformité) pour le contrôle du réalisé et la
   [facturation](facturation.md) de la rémunération d'ajustement.

Les offres retenues sont activées selon le principe de **préséance technico-économique**
(ordre croissant de prix pour la hausse, décroissant pour la baisse). La rémunération
est au **prix de l'offre** pour les offres spécifiques ou au **prix marginal** pour les
offres standards mFRR, après contrôle du volume réalisé par RTE.

??? quote "Source — rte-offres-service · Participer au mécanisme d'ajustement"
    > Un acteur d'ajustement, en lien avec des producteurs et des consommateurs, soumet
    > des offres d'équilibrage. Celles qui répondent au besoin en fonction de leur prix
    > et des contraintes du système électrique, sont appelées et activées par RTE. Ce
    > principe de sélection des offres est nommé « préséance technico-économique ».
    >
    > L'activation des ajustements est rémunérée au prix de l'offre ou au prix marginal
    > (selon le type d'offre) après un contrôle du volume réalisé effectué par RTE.

!!! warning "Source à vérifier — Délais de réponse et pénalités de non-conformité"
    Les délais de mobilisation (DMO), durées minimales d'utilisation et conditions de
    pénalisation en cas de non-conformité sont définis dans les Règles de Marché RM 2
    (chapitre 2.K et 2.L) non encore couverts en détail dans la base.

    ??? note "Pistes de sources"
        - **RM 2 — Mécanisme d'ajustement** (`rte-regles-marche`) : §2.K (interclassement),
          §2.L (contrôle du réalisé), §2.M (règlement des activations).

Voir aussi : [Dépôt des offres MA](depot-offres-ma.md) ·
[Services système](../valorisation/services-systeme.md).
