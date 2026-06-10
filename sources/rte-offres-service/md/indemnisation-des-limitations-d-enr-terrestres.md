---
source_url: https://www.services-rte.com/fr/decouvrez-nos-services-dacces-au/indemnisation-des-limitations-d-enr-terrestres.html
scraped_date: 2026-06-05
notes: ""
---

# Indemnisation des limitations d’ENR terrestres par RTE

# + RTE a adopté une approche pro-active de gestion des indemnisations et des corrections des périmètres d’équilibre associées, et engagé un projet d’industrialisation du processus d’indemnisation.  Cette page vous accompagne dans la mise en œuvre de ce changement.

#

#

# Bénéficiaires

- Producteurs d’EnR terrestres HTB
- Responsables d'Equilibre

# Contexte

RTE peut être amené à limiter l’injection d’EnR terrestres, dans le cadre de contraintes de transit liées notamment au dimensionnement optimal du réseau de transport.

Une limitation est une modification du flux de puissance à l’interface entre RTE et ses clients (signataires CART-P ou CART-D). Les limitations peuvent être envoyées :

- au producteur HTB
- au client de tête HTB d’un Groupement Multi-Producteurs (qui répartit les sous-limitations entre les producteurs HTB ayant souscrit au service de décompte)
- au poste source à l’interface des réseaux de transport et de distribution (le GRD répartit ensuite la limitation entre les producteurs HTA raccordés à ce poste source).

### Ventilation des limitations réalisées par RTE à la maille d’un poste client

![schema-cassiopee-fr1](/files/live/sites/services-rte/files/pictures/content/Schemas%20RTE2025-Cassiop%c3%a9e_FR1.png)

Toute limitation peut potentiellement engendrer un préjudice pour les producteurs, lié à une quantité d’énergie non évacuée (ENE) sur le RPT, ainsi que pour leur responsable d’équilibre, lié à un déséquilibre dans leur périmètre d’équilibre.

# Limitations sur le RPT

Le processus d’indemnisation des producteurs HTB se décompose en trois étapes :

![image-redimensionnable](/files/live/sites/services-rte/files/pictures/content/Schemas%20RTE2025-Cassiop%c3%a9e_FR2.png)

## Etape 1 : Calcul d’éligibilité

La première étape consiste à déterminer si la limitation ouvre droit à une indemnisation, conformément aux engagements inscrits dans le CART producteur, le contrat de gestion prévisionnel ou la convention de raccordement producteur.

Cette étape permet de valider les éléments suivants entre le producteur et RTE :

- la trace de la limitation (période, consigne, motif)
- son statut : indemnisable / potentiellement indemnisable / non indemnisable

Elle permet également de recueillir auprès du producteur :

- les éventuels sites ayant souscrit au service de décompte, sur lesquels a été répartie la limitation
- le tarif du client de tête ou des sites ayant souscrit au service de décompte, s’ils bénéficient d’un mécanisme de soutien (avec justificatif) : Obligation d’Achat (OA) ou Complément de Rémunération (CR)

## Etape 2 : Calcul de l’Energie Non Evacuée (ENE) et sa valorisation

Validation de l’ENE

L’Energie Non Evacuée est l’énergie que le Client n’est pas en mesure d’injecter sur le RPT du fait de la limitation. Elle est calculée, conformément à l’article 7.7 de la DTR, comme la différence entre :

- la Courbe de Référence, correspondant à la production théorique du producteur en l’absence de limitation, estimée par la méthode inscrite en DTR
- la Courbe de Mesure de la Production, correspondant à la production réelle du producteur du fait de la limitation, issue des données de comptage

### Calcul de l’Energie Non Evacuée

![image-redimensionnable-1](/files/live/sites/services-rte/files/pictures/content/Schemas%20RTE2025-Cassiop%c3%a9e_FR003.png)

Il existe deux méthodes de calcul de la Courbe de Référence :

Méthode d'estimation de l'ENE

Filière éolienne

Filière photovoltaïque




Méthode d'estimation de l'ENE

Méthode des Trapèzes

Filière éolienne

Durée de la limitation ≤ 150 min

Filière photovoltaïque

Durée de la limitation ≤ 60 min

Méthode d'estimation de l'ENE

Méthodes de K-Plus Proches Voisins Géographiques

Filière éolienne

Durée de la limitation > 150 min

Filière photovoltaïque

Durée de la limitation > 60 min




Afficher plus

Lorsque ces méthodes conduisent à une incapacité de calculer la Courbe de Référence, RTE peut être amené à demander une Courbe de Référence au producteur. L’envoi de cette Courbe de Référence Producteur se fera selon la trame prédéfinie qui sera communiquée par RTE et pourra être téléchargée via l’API “Compensation for curtailment” (cf chapitre « Détail des évolutions prévues pour l’industrialisation du processus d’indemnisation »).

A l’issue de cette étape, RTE demande au producteur de valider l’ENE de la limitation.

Valorisation de l’ENE

Les flux financiers entre les acteurs (dont l’indemnisation du producteur) et les tarifs d’indemnisation du producteur appliqués par RTE dans les deux cas de figure ci-dessous, sont décrits à l’article 7.7 de la DTR.

- Cas nécessitant une correction du périmètre d’équilibre

Depuis les limitations activées après le 14 octobre 2024, une correction du Périmètre d’Equilibre est mise en place lorsque le délai de prévenance de la limitation est insuffisant pour que le Responsable d’Equilibre puisse (ré)équilibrer son périmètre. L’article 7.7 de la DTR  précise les cas dans lesquels RTE procède à la correction du périmètre d’équilibre, d’une quantité d’énergie égale à l’ENE précédemment évaluée.

En cas d’itérations à l’étape précédente entre RTE et le producteur pour aboutir à une valeur de l’ENE, les mises à jour successives de l’ENE sont intégrées aux différentes échéances M+X de correction du périmètre d’équilibre, sans attendre la validation finale de l’ENE par le producteur.

Au final, en cas de déséquilibre, le coût de celui-ci est attribué à RTE dans le Compte Ajustement Ecart.

Toute contestation de la part du responsable d’équilibre sur la valeur de l’ENE doit se faire via le producteur.

Tant que le producteur n’a pas validé l’ENE, le responsable d’équilibre peut lui remonter sa contestation. Si le producteur valide l’ENE en moins de quinze jours après le calcul ou la dernière mise à jour de l’ENE, le responsable d’équilibre dispose néanmoins opérationnellement d’un délai incompressible de 15 jours après le calcul ou la mise à jour de l’ENE pour remonter une contestation au producteur et qu’elle soit prise en compte dans le processus nominal d’indemnisation. Passé ce délai, si l’ENE a été validée par le producteur, la contestation sera néanmoins étudiée par RTE, mais hors processus nominal, avec un temps de traitement potentiellement plus long.

Les dates de mise à jour l’ENE peuvent être détectées via l’API « Big Energy Curtailment » et sont affichées dans le service du Portail Services (voir ci-dessous le paragraphe « Outils mis à disposition des Responsables d’Equilibre »).

Les flux financiers entre les acteurs, dont l’indemnisation du producteur, subséquents à la correction de périmètre d’équilibre, diffèrent entre les acteurs en fonction du mécanisme de soutien dont bénéficie le producteur et sont décrits à l’article 7.7 de la DTR.

- Cas ne nécessitant pas une correction du périmètre d’équilibre

Lorsque la limitation est activée dans le respect du préavis de limitation pour que le responsable d’équilibre se rééquilibre, RTE ne procède pas à une correction du périmètre d’équilibre et indemnise le producteur de l’énergie non évacuée, conformément au CART-P, en tenant compte des tarifs de rachat dont il bénéficie dans le cadre de son mécanisme de soutien.

## Etape 3 : Facturation

En fonction des flux financiers établis à l’étape précédente, le processus de facturation a lieu entre le producteur et RTE ou entre le producteur et son responsable d’équilibre

# Limitations sur le RPD et impact sur les responsables d’équilibre

Les conditions d’indemnisation des producteurs HTA sont du ressort des gestionnaires de réseau de distribution, conformément aux conditions spécifiées dans le contrat d’accès au réseau (CARD) du producteur HTA au réseau de distribution.

L’éligibilité à correction des périmètres d’équilibre relève du cadre contractuel du gestionnaire de réseau de distribution concerné.

Dans ce cadre, les gestionnaires de réseau de distribution remontent à RTE l’intégralité des corrections de périmètre d’équilibre induites par les limitations de sites HTA sur leur réseau, que la limitation soit activée pour besoin RTE ou pour le besoin propre du GRD.

Ces données servent à la prise en compte des limitations HTA dans la correction des périmètres d’équilibre des responsables d’équilibre et l’attribution du coût des déséquilibres dans le Compte Ajustement Ecart au gestionnaire de réseau à l’origine de la demande de limitation.

# Détail des évolutions prévues pour l’industrialisation du processus d’indemnisation

## Outils mis à disposition des producteurs HTB :

A partir du 20 novembre 2025, les producteurs disposeront :

- d’un service « Visualiser et traiter les limitations » déployé sur le Portail Service
- d’une API « Compensation for curtailment » du Portail Data

pour mettre en œuvre les échanges de données et validations nécessaires au déroulement du processus d’indemnisation des limitations HTB.

L’utilisation de ce service et cette API devra alors être privilégiée à l’échange de mails actuel relatif à l’indemnisation des limitations.

En fonction de la date de fin de la limitation, celle-ci continuera d’être traitée par mail ou sera traitée via le Portail Services, selon le tableau suivant (un parallèle run est prévu sur le mois de septembre 2025):

Date de fin de la limitation

Traitement par mail

Traitement Portail Services




Date de fin de la limitation

≤ 31 août 2025

Traitement par mail

Traitement de l’ensemble du processus par mail

Traitement Portail Services

La limitation est visible en consultation

Date de fin de la limitation

Entre 1er et 30 septembre 2025

Traitement par mail

Traitement de l’étape d’éligibilité potentiellement par mail

Traitement Portail Services

Traitement de tout ou partie du processus via Portail Services

Date de fin de la limitation

≥ 1er octobre 2025

Traitement par mail

-

Traitement Portail Services

Traitement de l’ensemble du processus via Portail Services




Afficher plus

Dès l’ouverture du service, nous vous conseillons de renseigner les tarifs de vos sites, parmi :

- tarif d’Obligation d’Achat en €/MWh + justificatif
- tarif Complément de Rémunération en €/MWh + justificatif
- tarif Hors soutien (l’indemnisation se fera au prix SPOT)

ce qui sera l’occasion de vérifier la présence de l’exhaustivité de vos sites.

Un environnement de test de l’API est mis à disposition jusqu'à fin juin 2025 pour tester vos développements (voir modalités ci-dessous).

[Lien vers les conditions d’accès au service « Visualiser et traiter les limitations HTB »](/files/live/sites/services-rte/files/Conditions%20acces%20pour%20Service%20Visualiser%20et%20Traiter%20les%20Limitations.pdf "Conditions acces pour Service Visualiser et Traiter les Limitations.pdf")

[Lien vers les fonctionnalités du Services](/files/live/sites/services-rte/files/Fonctionnalit%c3%a9s%20du%20Service%20Visualiser%20et%20Traiter%20les%20limitations%20HTB.pdf "Fonctionnalités du Service Visualiser et Traiter les limitations HTB.pdf") [«](/files/live/sites/services-rte/files/Conditions%20acces%20pour%20Service%20Visualiser%20et%20Traiter%20les%20Limitations.pdf "Conditions acces pour Service Visualiser et Traiter les Limitations.pdf")[Visualiser et traiter les limitations HTB](/files/live/sites/services-rte/files/Fonctionnalit%c3%a9s%20du%20Service%20Visualiser%20et%20Traiter%20les%20limitations%20HTB.pdf "Fonctionnalités du Service Visualiser et Traiter les limitations HTB.pdf") ["](/files/live/sites/services-rte/files/Fonctionnalit%c3%a9s%20du%20Service%20Visualiser%20et%20Traiter%20les%20limitations%20HTB.pdf "Fonctionnalités du Service Visualiser et Traiter les limitations HTB.pdf")

[Lien vers la description, les conditions d’accès et les modalités de test de l’API « Compensation for curtailment »](/files/live/sites/services-rte/files/Description%20conditions%20acces%20et%20tests%20de%20API%20Compensation%20for%20Curtailment.pdf "Description conditions acces et tests de API Compensation for Curtailment.pdf")

[Lien vers le swagger de l’API « Compensation for curtailment »](/files/live/sites/services-rte/files/compensation_for_curtailment.7z "compensation_for_curtailment.7z")

[Lien vers le Guide Utilisateur de l’API« Compensation for curtailment »](/files/live/sites/services-rte/files/FR_GU_API_compensation_for_curtailment_v01.00.00.pdf "FR_GU_API_compensation_for_curtailment_v01.00.00.pdf")

## Outils mis à disposition des Responsables d’Equilibre :

1. Consultation des chroniques des limitations à la maille site producteur HTB

Les responsables d’équilibre reçoivent chaque fin de mois par mail l’ENE à la maille site et au pas 5 minutes de chaque limitation ayant fait l’objet d’une correction de périmètre d’équilibre.

A partir du 20 novembre 2025, ils disposeront d’un service du Portail Service « Visualiser les limitations HTB » et d’une API du Portail Data « Big Energy Curtailment » pour visualiser et télécharger ces chroniques. Ces données seront disponibles 5 ans.

Le service et l’API les renseigneront également sur le statut de traitement de l’ENE par le producteur (validée ou pas) et son niveau de prise en compte aux différentes échéances M+X de calcul des écarts.

Bascule de l'envoi par mail vers le service « Visualiser les limitations HTB » :

En fonction de la date de fin de la limitation, celle-ci continuera d’être envoyée par mail ou sera publiée sur le Portail Services, selon le tableau suivant (un parallèle run est prévu pour les limitations se terminant entre septembre et décembre 2025):

Date de fin de la limitation

Publication par mail

Publication Portail Services




Date de fin de la limitation

≤31 août 2025

Publication par mail

Envoi par mail jusqu’à mi 2026

Publication Portail Services

-

Date de fin de la limitation

Septembre à Décembre 2025

Publication par mail

Envoi par mail jusqu’à mi 2026

Publication Portail Services

A partir de Décembre 2025

Date de fin de la limitation

≥1er janvier 2026

Publication par mail

-

Publication Portail Services

A partir de Janvier 2026




Afficher plus

Nous vous invitons à conserver les mails reçus relatifs aux limitations dont la date de fin est antérieure ou égale au 31 août 2025, qui ne seront pas reprises dans le Portail Services.

[Lien vers les conditions d’accès au service « Visualiser les limitations HTB »](/files/live/sites/services-rte/files/Conditions%20acces%20pour%20Service%20Visualiser%20les%20Limitations%20HTB.pdf "Conditions acces pour Service Visualiser les Limitations HTB.pdf")

Bascule vers l’API « Big Energy Curtailment» :

L’ouverture du service est accompagnée de la mise à disposition de l’API « BIG Energy Curtailment », qui contient les même données que le service et permet de récupérer :

- la liste des limitations et l’état d’avancement de leur prise en compte dans le calcul d’écart.
- les dernières mises à jour depuis une date de référence

et pour chaque limitation :

- la chronique d’ENE (en kW) au pas 15 minutes (dupliquée sur les pas 5 min du quart d’heure)
- la chronique d’injection (en kW) au pas 5 minutes

[Lien vers les conditions d’accès à l’API « Big Energy Curtailment »](/files/live/sites/services-rte/files/Conditions%20acces%20pour%20API%20Big%20Energy%20Curtailment.pdf "Conditions acces pour API Big Energy Curtailment.pdf")

[Lien vers le swagger de l’API « Big Energy Curtailment »](/files/live/sites/services-rte/files/big_energy_curtailment.7z "big_energy_curtailment.7z")

[Lien vers le Guide Utilisateur de l’API « Big Energy Curtailment »](/files/live/sites/services-rte/files/FR_GU_API_Big_Energy_Curtailment_v01.00.00.pdf "FR_GU_API_Big_Energy_Curtailment_v01.00.00.pdf")

2. Service de publication des corrections de périmètre à la maille RE

Depuis mars 2023, les responsables d’équilibre ont accès aux écarts induits par les limitations HTA via le service « Visualiser les écarts valorisés » et son API Big Imbalance.

Depuis la date d’application du 14 octobre 2024, les écarts induits par les limitations HTB sont agrégés aux écarts induits par les limitations HTA dans ce service et son API.

Les écarts induits par les limitations HTA et HTB sont accessibles :

- Depuis le service via le téléchargement des fichiers « Flexibilité\_Baisse » et « Flexibilité\_Hausse »
- Depuis l’API via la requête des données de type Y23 et Y25

Lien vers [le guide d’implémentation de l’API Big Imbalance 3.0.4](/files/live/sites/services-rte/files/FR_GU_API_Big_Imbalance_v03.01.04.pdf "FR_GU_API_Big_Imbalance_v03.01.04.pdf ") applicable au 1er avril 2025.

# Documentation de référence

- [DTR -  Article 7.7  – Indemnisation des limitations Enr : éolien et photovoltaïque terrestre](https://www.services-rte.com/files/live/sites/services-rte/files/documentsLibrary/ARTICLE_7.7_2376_fr)
- [DTR Article 8.13 – Trame type du Contrat d’accès au Réseau Public de Transport pour les clients producteurs CART-P](https://www.services-rte.com/files/live/sites/services-rte/files/documentsLibrary/ARTICLE_8.13_-_TRAME-TYPE_DU_CONTRAT_D_ACCES_AU_RESEAU_PUBLIC_DE_TRANSPORT_POUR_LES_CLIENTS_PRODUCTEURS_7586_fr.zip)
- [DTR Article 8.8.1 – Contrat relatif à la Gestion Prévisionnelle de la production photovoltaïque et éolienne](https://www.services-rte.com/files/live/sites/services-rte/files/documentsLibrary/Article_8.8.1_-_Contrat_relatif_à_la_gestion_prévisionnelle_de_la_production_photovoltaïque_et_éolienne_9726_fr)
- [DTR Article 8.4 – Trame de Convention de Raccordement producteur et/ou stockeur - Conditions Générales et Particulières](https://www.services-rte.com/files/live/sites/services-rte/files/documentsLibrary/ARTICLE 8.4 2807 fr.7z)
- [Règles de Marché – Chapitre 3 – Responsable d’Equilibre](https://www.services-rte.com/files/live/sites/services-rte/files/documentsLibrary/RM-3-RESPONSABLE_D_EQUILIBRE-V01-20240401_0953_fr)  (Correction des périmètres d’équilibre : 3.L.5.1.3) (Prise en compte dans le compte ajustement écarts : 3.Q.5)

# Contact

Pour toute question, veuillez contacter [RTE-INDEMNISATIONLIMITATIONENR@rte-france.com](mailto:RTE-INDEMNISATIONLIMITATIONENR@rte-france.com) .
