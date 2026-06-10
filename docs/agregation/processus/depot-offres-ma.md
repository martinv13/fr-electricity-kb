# Dépôt des offres MA

Constitution et soumission des **offres d'ajustement** à RTE pour les Entités d'Ajustement
(EDA) du portefeuille, en exécution de l'obligation de mise à disposition décrite en
[Participation au MA](../obligations/participation-ma.md).

Périmètre : ce processus prépare et dépose les offres. Le traitement des ordres reçus est
en [Activations sur le MA](activations-ma.md) ; la valorisation en
[Services système](../valorisation/services-systeme.md).

Entrées :

- Capacités disponibles à la hausse / à la baisse par EDA (issues de la
  [prévision court terme](previsions-court-terme.md) et de l'état des installations).
- Coûts marginaux de modulation et stratégie de prix d'offre.

Sorties :

- Offres d'ajustement (volume, prix, plage horaire) déposées auprès de RTE.

## Déroulement

1. **Évaluer** la flexibilité disponible par EDA (marge à la hausse/baisse compte tenu du
   programme et des contraintes techniques).
2. **Construire** les offres (volume, prix, bornes temporelles) selon la stratégie de prix.
3. **Soumettre** les offres à RTE via la plateforme dédiée, dans les délais de guichet.
4. **Actualiser** les offres au fil des guichets si la disponibilité évolue.

Il existe deux types d'offres d'ajustement : les **offres spécifiques** (exclusivement
pour les besoins nationaux, caractéristiques libres) et les **offres standards mFRR**
(partagées au niveau européen via MARI, gabarit prédéfini). Les premières peuvent être
soumises dès J-7 et jusqu'à l'infrajournalier (guichets à chaque quart d'heure après
MA₅) ; les offres standards mFRR ont 96 guichets infrajournaliers, clôturés 25 minutes
avant chaque Période de Validité. La soumission s'effectue via les applications marchés
RTE (certificat PKI requis).

??? quote "Source — rte-offres-service · Participer au mécanisme d'ajustement"
    > Les offres d'équilibrage destinées à être partagées au niveau européen sur des
    > plateformes d'équilibrage sont dites standards et ont des caractéristiques qui
    > doivent respecter un gabarit prédéfini. Celles destinées exclusivement aux besoins
    > d'équilibrage en France métropolitaine continentale sont dites spécifiques et leurs
    > caractéristiques sont précisées par l'acteur d'ajustement.
    >
    > […] l'accès aux services et applications Marchés permettant d'envoyer des programmes
    > d'appel, de soumettre des offres d'ajustement spécifiques ou standards, de recevoir
    > des ordres d'ajustement, renvoyer des programmes de marche et récupérer les données
    > de valorisation des ajustements.

??? quote "Source — rte-regles-marche · RM 2 — Mécanisme d'ajustement, § 2.J.3.1"
    > Pour une Journée J, l'Acteur d'Ajustement peut soumettre ses premières offres à
    > partir de 00h00 en J-7.
    >
    > À partir de la date MA₁₁, à chaque Journée J correspondent 96 Guichets
    > infra-journaliers dont la clôture est positionnée 25 minutes avant chaque début de
    > Période de Validité. [Pour les offres spécifiques] le premier Guichet
    > infra-journalier pour le Jour J est le Guichet de 23h en J-1 [après la date MA₅].

Voir aussi : [Participation au MA](../obligations/participation-ma.md) ·
[Activations sur le MA](activations-ma.md).
