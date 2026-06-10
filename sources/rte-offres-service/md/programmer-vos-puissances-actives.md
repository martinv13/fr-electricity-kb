---
source_url: https://www.services-rte.com/fr/decouvrez-nos-offres-de-services/programmer-vos-puissances-actives.html
scraped_date: 2026-06-05
notes: ""
---

# Programmer vos puissances actives

# Bénéficiaires

- Acteurs de marché
- Producteurs

# Principe de la programmation

Pour permettre à RTE d’avoir dès le J-1 une vision fine des réserves à sa disposition et de  gérer l’équilibre offre-demande en temps réel, les acteurs de marché doivent envoyer, en fonction des actifs composant leur portefeuille d’activité :

- leurs programmes de production prévisionnels et contraintes techniques (responsables de programmation),
- leur programmation en service système fréquence (responsables de réserve)
- ainsi que leurs offres d’ajustement (acteurs d’ajustement).

Ces données sont attendues avant l’heure limite d’accès au réseau, soit J-1 à 16h30. Elles peuvent être réactualisées au cours de la journée J à chaque guichet infrajournalier.

La programmation consiste à transmettre à RTE, chaque jour pour le lendemain, un programme d’appel contenant la chronique de puissance active d’une unité élémentaire de programmation pour une journée J. Elle permet à RTE de connaître les [marges](/fr/visualisez-les-donnees-publiees-par-rte/capacites-d-equilibrage.html "Capacités d'équilibrage") qui seront disponibles le lendemain, mais également de mieux anticiper les contraintes réseau.

La programmation concerne tous types d’acteurs et pas seulement ceux participant au mécanisme d’ajustement. Elle est obligatoire pour chaque installation raccordée au Réseau Public de Transport, et lorsqu’elles sont non marginales, pour chaque installation raccordée à un Réseau Public de Distribution.

# Comment envoyer vos programmes

Au préalable, il est nécessaire de déclarer dans l’application [GIPSE](https://secure-apps.iservices.rte-france.com/gipse/) la résolution des programmes qui seront envoyés : pas 30’, 15’ ou 5’.

Ensuite, la transmission des programmes d’appel s’effectue via l’application [TOPASE](https://secure-apps.iservices.rte-france.com/topase-web/). Pour vous y connecter, vous devez posséder un [certificat PKI](/home/form-si-pki-access-request.html "Demander un certificat PKI (accès au SI)") et les droits relatifs à l’application.

L’envoi de programmes pour une journée de livraison J est possible à partir de J-7 avec, a minima, une première version attendue au plus tard à 12h30 J-1. Les programmes peuvent ensuite être réactualisés à chaque guichet horaire de la journée jusqu’à 22h J afin de donner la meilleure vision possible à RTE.

## Qu’est-ce qu’un programme d’appel ?

Un programme d’appel pour une journée de livraison J se présente sous la forme d’un quintuplet composé de 5 chroniques au pas 30’, 15’ ou 5’ :

- chronique de puissance active
- chronique de réserve primaire à la hausse
- chronique de réserve primaire à la baisse
- chronique de réserve secondaire à la hausse
- chronique de réserve secondaire à la baisse

# Contractualiser avec RTE

Pour devenir responsable de programmation, vous devez vous conformer au Chapitre 1 « Dispositif de Programmation » des Règles de Marché établies en [concertation](https://www.concerte.fr/) avec les acteurs de marché et approuvées par la Commission de régulation de l’énergie, en signant un accord de participation en qualité de responsable de programmation.

Pour ce faire, vous devez :

1. Compléter et renvoyer le formulaire de demande d'acquisition de la qualité de responsable de programmation, disponible dans le Chapitre 1 « Dispositif de Programmation » des Règles de Marché (annexe 1.A1), ainsi que les documents et informations listés dans le formulaire,
2. Envoyer les informations figurant dans le document suivant : [Liste des éléments à fournir pour l’accord de participation en qualité d’acteur d’ajustement et/ou responsable de programmation](/files/live/sites/services-rte/files/pdf/Mecanisme%20d'ajustement/Elements-a-fournir-pour-AP-AA-RP.docx "Elements-a-fournir-pour-AP-AA-RP.docx"),
3. Déclarer les éléments constitutifs de votre périmètre de programmation par le biais du modèle mis à disposition en annexe 1.A.3 du Chapitre 1 « Dispositif de Programmation » des Règles de Marché,
4. Réaliser les tests SI préalables au démarrage de votre activité.

# Informations complémentaires

- [Liste des responsables de programmation](/files/live/sites/services-rte/files/Liste%20AP%20RP%20actifs%20au%2001%2003%202026.pdf "Liste AP RP actifs au 01 03 2026.pdf")
- [Participer  au mécanisme d'ajustement](/fr/decouvrez-nos-offres-de-services/participer-au-mecanisme-d-ajustement.html "Participer au mécanisme d'ajustement")
- [Fournir des services système fréquence](/fr/decouvrez-nos-offres-de-services/fournir-des-services-systeme-frequence.html "Fournir des services système fréquence")

# Documentation de référence

- [Règles de Marché : Dispositions générales](/files/live/sites/services-rte/files/documentsLibrary/RM-0-DISPOSITIONS_GENERALES-20260101.V2_3930_fr "RM-0-DISPOSITIONS_GENERALES-20260101.V2_3930_fr")
- [Règles de Marché : Chapitre 1 - Dispositif de Programmation](/files/live/sites/services-rte/files/documentsLibrary/RM-1-PROGRAMMATION-V02-20260101_9132_fr "RM-1-PROGRAMMATION-V02-20260101")
- [Guide d’implémentation des échanges de données avec RTE pour la gestion des périmètres, le contrôle du réalisé et le versement fournisseur dans le cadre du Mécanisme d’Ajustement](/files/live/sites/services-rte/files/Guide_implementation_donnees_MA_v3.0_20250207.pdf "Guide_implementation_donnees_MA_v3.0_20250207.pdf")
- [Documentation GIPSE pour la déclaration des périmètres d'ajustement](/files/live/sites/services-rte/files/Documentation-GIPSE-2025-01.7z "Documentation-GIPSE-2025-01.7z")
- [Documentation TOPASE pour l’envoi des offres d’ajustement standards et spécifiques ainsi que les programmes d’appel](/files/live/sites/services-rte/files/Guide%20Impl%c3%a9mentation%20TOPASE%20V2.2_FR.7z "Guide Implémentation TOPASE V2.2_FR.7z")
- [Règles d'agrégation des EDP multisites](/files/live/sites/services-rte/files/R%c3%a8gles%20d'agr%c3%a9gation%20des%20EDP%20multisites.pdf "Règles d'agrégation des EDP multisites.pdf (Présentation PowerPoint)")

# Contact

Pour toute question, veuillez contacter [marketservices@rte-france.com](mailto:marketservices@rte-france.com).
