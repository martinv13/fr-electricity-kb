# Obligation d'achat (OA)

Régime de soutien dans lequel l'énergie produite est vendue à un **acheteur obligé**
(EDF OA ou une entreprise locale de distribution) à un **tarif d'achat fixé** par arrêté,
indépendant du prix de marché. Concerne historiquement les petites installations ENR sous
contrat d'obligation d'achat.

Périmètre : cette page décrit le **régime de revenu** OA. La relation contractuelle
producteur ↔ acheteur obligé et les flux énergétiques associés sont gérés par
l'agrégateur via la [gestion de périmètre](../processus/gestion-perimetre.md).

## Principe

Sous obligation d'achat, la totalité de l'énergie injectée est cédée à l'acheteur obligé
au tarif réglementé. La **recette marché est quasi-nulle** pour le producteur : le revenu
provient du tarif d'achat, non de la vente sur les bourses.

Le rôle de l'agrégateur se limite alors au **portage de la responsabilité d'équilibre et
à la programmation** : il ne crée pas de valeur de trading puisque le prix est fixe.

L'acheteur obligé est EDF ou, si l'installation est raccordée au réseau de distribution
dans leur zone de desserte, une entreprise locale de distribution (ELD). Les filières
éligibles (ENR, cogénération, valorisation déchets…) et les puissances maximales sont
précisées par décret.

??? quote "Source — legifrance-code-energie · Code de l'énergie, art. L314-1"
    > Sous réserve de la nécessité de préserver le fonctionnement des réseaux,
    > Electricité de France et, si les installations de production sont raccordées aux
    > réseaux publics de distribution dans leur zone de desserte, les entreprises locales
    > de distribution chargées de la fourniture sont tenues de conclure, lorsque les
    > producteurs intéressés en font la demande, un contrat pour l'achat de l'électricité
    > produite sur le territoire national par les installations dont la liste et les
    > caractéristiques sont précisées par décret parmi les installations suivantes :
    >
    > 2° Les installations de production d'électricité qui utilisent des énergies
    > renouvelables, à l'exception des énergies mentionnées au 3°, ou les installations
    > qui mettent en œuvre des techniques performantes en termes d'efficacité énergétique
    > telles que la cogénération. Les limites de puissance installée des installations
    > de production qui peuvent bénéficier de l'obligation d'achat sont fixées par décret.

!!! warning "Source à vérifier — Niveaux de tarif par filière"
    Les tarifs d'achat (€/MWh) et les conditions d'éligibilité détaillées sont fixés
    dans les arrêtés tarifaires par filière non encore ingérés dans la base.

    ??? note "Pistes de sources"
        - **Arrêtés tarifaires OA par filière** (PV, éolien, hydraulique, biogaz) :
          niveaux de tarif et conditions d'éligibilité.
        - À ingérer via `/add-source` pour les filières prioritaires.

## Rémunération de l'agrégateur

Le service rendu se limitant au portage RE et à la programmation, la rémunération de
l'agrégateur est **faible** : portage RE seul ou abonnement fixe. Voir
[Pricing](../processus/pricing.md) pour la structure tarifaire du service.

Voir aussi : [Complément de rémunération](complement-remuneration.md) (régime de soutien
le plus courant pour les nouvelles installations agrégées).
