# Mécanisme de capacité

Revenu complémentaire tiré de la **certification de la capacité** d'un parc de production
et de sa disponibilité pendant les périodes de pointe. Les installations ENR peuvent
valoriser leur contribution à la sécurité d'approvisionnement, sous réserve de leur
contribution effective lors des périodes de pointe.

Périmètre : cette page décrit le **régime de revenu capacité** côté production agrégée.
Le mécanisme côté **obligation des fournisseurs** est traité dans
[Fourniture — Mécanisme de capacité](../../fourniture/obligations/index.md#mécanisme-de-capacité--obligation-fournisseur).
La certification opérationnelle (EDC, TPC) relève de la
[gestion de périmètre](../processus/gestion-perimetre.md).

## Principe pour un producteur ENR

La capacité d'un parc est **certifiée** auprès de RTE, qui délivre des **garanties de
capacité (GC)** valorisables. Le producteur (ou l'agrégateur mandaté) propose cette
capacité aux enchères et perçoit un revenu en contrepartie d'un **engagement de
disponibilité** pendant les périodes de pointe.

**Mécanisme historique (AL 2017-2026).** Les exploitants de capacité en service 4 ans
avant l'année de livraison ont l'obligation de certifier leur capacité auprès de RTE.
Ils reçoivent des **garanties de capacité (GC)** vendables aux acteurs obligés de gré à
gré ou lors des enchères EPEX Spot. La certification fait de l'exploitant un **titulaire
d'EDC** (Entité de Certification).

??? quote "Source — rte-offres-service · Mécanisme de capacité — AL 2017-2026"
    > Les exploitants de capacité s'engagent à rendre leurs capacités (MW) disponibles
    > pendant les périodes de pointe hivernale. L'engagement de disponibilité en MW pris
    > sur une année est établi dans un contrat de certification avec RTE et constitue le
    > niveau de capacité certifié (NCC). RTE délivre, au titulaire du contrat, des
    > garanties de capacité (GC) qu'il peut vendre aux acteurs obligés de gré à gré ou
    > lors des sessions de marché organisées par EPEX spot.

**Nouveau mécanisme (PL 2026-2036, opérationnel depuis novembre 2026).** Design
centralisé : RTE contractualise lui-même le volume de capacité nécessaire via des
enchères compétitives. Les rôles de Titulaire et de Responsable de Périmètre de
Certification (RPC) sont fusionnés en un rôle unique, le **Titulaire de Périmètre de
Certification (TPC)**. Les enchères sélectionnent les capacités en deux temps (enchère
principale ~4 ans avant la PL, enchère d'ajustement ~1 an avant).

??? quote "Source — rte-offres-service · Participer au nouveau mécanisme de capacité"
    > RTE contractualise, pour le compte de la collectivité, le volume de capacité en MW
    > nécessaire à la sécurité d'approvisionnement de la France pour une période de
    > livraison donnée. Cette période correspond à un hiver électrique à cheval sur deux
    > années civiles.
    >
    > Les rôles de Titulaire et de Responsable de Périmètre de Certification (RPC) du
    > mécanisme de capacité actuel sont fusionnés en un rôle unique : celui de Titulaire
    > de périmètre de certification (TPC), qui est l'acteur responsable vis-à-vis de RTE
    > des engagements de disponibilité de son périmètre.

!!! warning "Source à vérifier — Niveaux de capacité certifiée par filière ENR"
    La capacité effectivement certifiable par filière (éolien, PV, hydraulique) et les
    règles de contrôle de disponibilité lors des périodes de pointe restent à sourcer en
    détail (arrêtés d'application non encore ingérés).

    ??? note "Pistes de sources"
        - **Arrêté du 18 mars 2026** (règles opérationnelles du nouveau mécanisme).
        - **RTE — Paramètres et acteurs** (données publiées par RTE sur le portail).

## Rôle de l'agrégateur

L'agrégateur peut agir comme **Titulaire de Périmètre de Certification (TPC)** pour le
compte des producteurs : dépôt de la demande de certification, gestion des engagements de
disponibilité et vente des GC. Ce service s'ajoute au portage RP/RE.

Voir aussi : [Gestion de périmètre](../processus/gestion-perimetre.md) ·
[Pilotage & marge](../processus/pilotage-marge.md).
