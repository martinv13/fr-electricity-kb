---
source_url: https://www.services-rte.com/fr/decouvrez-nos-offres-de-service/decouvrez-l-offre-de-donnees-de-RTE.html
scraped_date: 2026-06-05
notes: ""
---

# Découvrez l’offre de données de RTE

+ RTE met à disposition de nombreux services de données, publiques et privées, pour permettre à ses clients de piloter leurs activités sur le réseau de transport d’électricité. Du compteur au catalogue de données, débutants ou experts, nous vous invitons à plonger dans l’offre de données de RTE.

# Bénéficiaires

- Producteurs
- Distributeurs
- Consommateurs
- Acteurs de marché

# Le cycle de vie de la donnée de comptage

RTE permet à quiconque d’accéder à des données publiques, et à ses clients ou tiers mandatés par ses clients de consulter ou de récupérer des données privées.

Les données restituées de chaque compteur (données brutes) sont collectées et archivées par RTE. Une fois validées, elles sont utilisées  pour produire de nouvelles données. Les données issues de ces calculs sont utilisées dans les services de données de RTE.

![image-redimensionnable](/files/live/sites/services-rte/files/pictures/schema-offre/Schemas%20RTE_5-01FR.png)

# Acquisition des données brutes

Les clients connectés au Réseau de Transport d’Electricité sont titulaires d’un Contrat d’Accès au Réseau (CART) auquel est annexé un schéma du site client et une nomenclature des installations de comptage (usuellement Annexe 1 du CART). Cette annexe décrit le positionnement et les caractéristiques des installations nécessaires à l’acquisition des données utilisées dans le contrat.

En fonction de sa complexité, chaque site client comporte une ou plusieurs installations de comptage. Chaque installation répond à des exigences décrites dans la [Documentation Technique de Référence (Chapitre 4 – Contribution des utilisateurs aux performances du RPT – Article 4.8 – Comptage)](https://www.services-rte.com/files/live/sites/services-rte/files/documentsLibrary/24-01-17%20article%204-8%20%20v3_fr). Pour garantir des mesures fiables, les installations sont toutes équipées d’un compteur principal et d’un compteur de secours.

Chacune d’elles délivrent 4 types de données toutes les minutes :

- L‘Energie active soutirée exprimée en puissance moyenne sur la période (kW)
- L’Energie active injectée en puissance moyenne sur la période (kW)
- L’Energie réactive soutirée exprimée en puissance moyenne sur la période (kVAr)
- L’Energie réactive injectée exprimée en puissance moyenne sur la période (kVAr)

Certaines installations d’ancienne génération (environ 10%), délivrent les données toutes les 10 minutes et la collecte s’effectue une fois par jour. Elles sont progressivement remplacées par RTE.

Ces données appelées « données brutes » sont collectées par RTE toutes les 5 minutes et sont archivées de manière sécurisée pendant 5 ans. Elles ne subissent aucune action d’ajustement ou de remplacement et restent accessibles à tout moment.

Le pas de mesure des installations de comptage est de 1 minute mais RTE propose également un accès aux données au pas 10 min.

# Validation des données

Les « données brutes » sont soumises à un processus visant à détecter et traiter les dysfonctionnements d’installations de comptage ou les absences de mesures. Ce processus, appelé « validation des données » et décrit dans le [Contrat d’Accès au Réseau (CART)](https://www.services-rte.com/files/live/sites/services-rte/files/pdf/raccordement/23-05-18_article_8-11__v1.1.pdf), s’appuie sur des contrôles qualité et des déclenchements d’alertes.

Dans plus de 99,5% des cas, les données brutes sont automatiquement validées en J+1 à 8h mais les situations qui le demandent sont examinées par les équipes de RTE. Si nécessaire, les données brutes font l’objet d’une analyse, d’une correction et le cas échéant d’un remplacement. Dans ce cas, la donnée la plus récente écrase la précédente en affichage, mais chaque version des données reste archivée et indicée. Enfin, si les installations de comptage sont trop éloignées du point de connexion, RTE procède à des corrections pour tenir compte des pertes sur le réseau intérieur du client et pour ramener la valeur des mesures au point de connexion.

Une fois validées, les données peuvent être utilisées dans le processus de combinaison qui alimente le catalogue de données, la facturation des services de RTE ou la certification des transactions de marché. Si un dysfonctionnement est détecté tardivement, les données pourront être régularisées jusqu’à 5 ans en arrière mais cela reste exceptionnel (moins de 0,01 % des données).

# Combinaison des données

Pour être utilisées dans les processus de facturation et de certification des transactions de marché, les données validées vont intégrer différentes formules de calcul ou vont se combiner pour produire de nouvelles données. Les données issues de ces calculs sont utilisées dans les services de RTE. A chaque service correspond une formule de calcul également appelée « combinaison linéaire ». Toutes les formules de calculs sont annexées aux contrats liant RTE à ses clients.

Les deux exemples suivants de services de « données combinées » sont les plus couramment utilisés mais RTE propose un vaste catalogue de données (voir la page ["Utilisation des données dans les services"](/fr/decouvrez-nos-offres-de-service/utilisation-des-donnees-dans-les-services.html "Utilisation des données dans les services")) :

Les « données réseau » se présentent en 2 tableaux de charges représentatifs des flux d’énergie active nets et des flux d’énergie réactive nets pour un point de connexion ou un point de regroupement. Ces données sont utilisées dans la facturation de l’accès au réseau. Pour les obtenir, les mesures ayant suivi le processus de validation sont combinées entre elles par des formules de calculs annexées aux contrats d’accès au réseau.

Exemple de formule :

Energie Active nette =  ∑ Energies Actives soutirées par le site - ∑ Energies Actives injectées par le site
Energie Réactive nette = ∑ Energies Réactives soutirées par le site - ∑ Energies Réactives injectées par le site

Les « données physiques » se présentent en 2 tableaux de charges représentatifs des flux d’énergie active soutirés et des flux d’énergie active injectés pour un site donné. Elles représentent la contribution du site au dispositif responsable d’équilibre pour un périmètre donné. Pour les obtenir, les mesures ayant suivi le processus de validation sont combinées entre elles par des formules de calculs annexées aux contrats d’accès au réseau.

Exemple de formule :

Energie Active soutirée =  ∑ Energies Actives soutirées par le site
Energie Active injectée = ∑ Energies Actives injectées par le site

# Documentation de référence

- [Documentation Technique de Référence](https://www.services-rte.com/files/live/sites/services-rte/files/documentsLibrary/24-01-17%20article%204-8%20%20v3_fr)
- [Trame CART - chapitre 4](https://www.services-rte.com/files/live/sites/services-rte/files/pdf/raccordement/23-05-18_article_8-11__v1.1.pdf)

# Contact

Pour toute demande d’information, veuillez contacter [votre interlocuteur commercial privilégié](https://www.services-rte.com/home/cel/mes-contacts.html "Mes contacts") ou l’adresse email générique de [votre service commercial de référence.](https://www.services-rte.com/fr/nous-contacter.html "Nous contacter")

# Informations complémentaires

- [Le service de décompte](https://www.services-rte.com/fr/decouvrez-nos-offres-de-services/service-de-decompte-differencier-les-flux-d-energie-pour-acceder-aux-marches.html)
