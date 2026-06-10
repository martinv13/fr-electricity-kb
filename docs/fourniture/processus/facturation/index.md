# Facturation

Émettre la facture de fourniture du client à partir des données de comptage Enedis, des
données contractuelles et de la facture TURPE, puis encaisser et régulariser sur index réels.
Le recouvrement des impayés relève des [Risques financiers](../risques-financiers/index.md#risque-credit-client).

Entrées :

- donnée de consommation GRD
- contrat de fourniture
- facture TURPE

Sortie :

- facture

---

## Cycle de facturation

### Données d'entrée

La facture repose sur trois sources de données :

1. **Index ou courbes de charge** transmis par Enedis via SGE :
   - Sites télérelevés (C1-C4, C5 Linky) : courbes de charge demi-horaires disponibles
     J+1 à J+3 ; permettent une facturation sur consommation réelle.
   - Sites non télérelevés (C5 classique) : index relevés mensuellement ou
     bi-mensuellement ; la consommation entre deux relevés est estimée par profilage.

2. **Données contractuelles** : prix unitaire (€/MWh), puissance souscrite, option
   tarifaire TURPE, date d'entrée en vigueur.

3. **Données réglementaires** : grilles TURPE 7 en vigueur, tarif d'accise sur
   l'électricité applicable au client (tarif normal ou réduit), taux de CTA, TVA (20 %).

??? warning "Source à vérifier — Délai J+1 à J+3 pour les données télérelevées"
    Piste :

    - **enedis-documentation — Enedis-MOP-CF_043e, §3.2** (source déjà dans la base) :
      la citation ci-dessous couvre le délai mensuel (3ème jour ouvré M+1). Vérifier si
      une section du même document (ou un flux SGE dédié) précise le délai quotidien
      J+1/J+3 pour les courbes de charge demi-horaires des sites Linky.

??? quote "Source — cre-guide-bonnes-pratiques · Section 1 — Périmètre"
    > « En électricité, cela correspond aux consommateurs professionnels dont les sites
    > ont une puissance de raccordement supérieure à 36 kVA, ce qui renvoie aux segments
    > C1 à C4 des gestionnaires de réseaux de distribution et de transport d'électricité. »

??? quote "Source — rte-regles-marche · RM 3 V02 — §3.R.3.3.1.1 Profilage"
    > « Le Profilage est nécessaire pour calculer les consommations, au Pas Demi-Horaire
    > avant la Date du 5 octobre 2024 et au Pas Quart d'Heure à compter de la date du
    > 5 octobre 2024, des Sites pour lesquels sont utilisés les Index de mesure relevés
    > avec une périodicité plus longue (semestrielle par exemple) incompatible avec le
    > pas de temps exigé par la Reconstitution des Flux.
    >
    > Le seuil de puissance souscrite en dessous duquel la consommation des Sites peut
    > être calculée par Profilage, retenu dans la Délibération 2019-217 de la CRE du
    > 26/09/2019, est de 37 kVA. »

### Périodicité

| Type de client | Fréquence habituelle | Base de facturation |
|---|---|---|
| HTA (C1-C4) | Mensuelle | Courbe de charge réelle |
| BT > 36 kVA télérelevé (C5 Linky) | Mensuelle | Courbe de charge réelle |
| BT ≤ 36 kVA non télérelevé | Mensuelle ou bimestrielle | Index estimés + régularisation |

??? quote "Source — enedis-documentation · Enedis-MOP-CF_043e — §7.8.1.1 Facturation cyclique de l'utilisation des Réseaux"
    > Les factures sont émises :
    >
    > - bimestriellement, pour tous les Points de Livraison BT dont la puissance est
    >   inférieure ou égale à 36 kVA ne disposant pas d'un Compteur Communicant,
    > - mensuellement, pour tous les autres Points de Livraison.

```sequence
actors:
  - id: G
    label: Enedis
  - id: F
    label: Fournisseur
  - id: C
    label: Client

phases:
  - id: P1
    label: Collecte des données
    note: mensuelle
    messages:
      - from: G
        to: F
        label: Données de comptage PDL
        data: [index ou courbes de charge, "J+1 à J+3 pour télérelevés"]
      - from: G
        to: F
        label: Facture TURPE + CTA
        data: [CG + CC + CS selon grille TURPE 7]
        style: financial

  - id: P2
    label: Émission de la facture
    messages:
      - from: F
        to: F
        label: Calcul de la facture client
        data: ["énergie × prix unitaire", TURPE + accise électricité + TVA]
        style: self
      - from: F
        to: C
        label: Facture de fourniture
        data: [part énergie + acheminement + taxes]
      - from: C
        to: F
        label: Paiement
        data: [délai légal 30 jours]
        style: financial

  - id: P3
    label: Régularisation sur index réels
    note: sites non télérelevés
    messages:
      - from: G
        to: F
        label: Index réels après relevé terrain
        data: [remplace estimations cycliques]
      - from: F
        to: F
        label: Calcul écart et régularisation
        style: self
      - from: F
        to: C
        label: Facture rectificative
        data: [avoir ou complément de paiement]
```

Enedis met à disposition du fournisseur les données de chaque PDL — issues de relevés ou
d'estimations cycliques — **une fois par mois**. Les délais précis varient selon le type
de comptage :

- Sites télérelevés (courbe de charge validée du mois M) : **au plus tard le 3ème jour ouvré du mois M+1**.
- Sites non télérelevés (index relevés) : **avant 22h le 3ème jour ouvré** suivant la date théorique de relevé (pour 90 % des données).

La fréquence de facturation de la part acheminement ne peut être inférieure à une fois par an.

??? quote "Source — enedis-documentation · Enedis-MOP-CF_043e — §3.2 Mise à disposition des données · §Mise à disposition mensuelle de la Courbe de Charge · §4 Facturation"
    > Les données de chaque Point de Livraison, issues de relevés ou estimations cycliques,
    > sont mises à disposition du Fournisseur une fois par mois. 90% des données issues des
    > relevés au titre du mois M sont mises à disposition avant 22h le troisième Jour Ouvré
    > suivant leur date théorique de relevé.
    >
    > Le GRD adresse au Fournisseur […] les puissances actives validées sur une période
    > d'intégration consécutive et de même durée relatives au mois M, au plus tard le
    > troisième jour ouvré du mois M+1.
    >
    > [...] Pour un Point de Livraison donné, la fréquence de facturation de la part
    > utilisation des réseaux ne peut être inférieure à une fois par an.

### Structure d'une facture

Une facture de fourniture d'électricité pour un client professionnel comprend
typiquement :

- **Part énergie** : consommation (MWh) × prix unitaire hors taxes
- **Contribution au mécanisme de capacité** : incluse dans le prix fixe, ou ligne séparée selon le contrat
- **TURPE** : composantes CG + CC + CS + CMDPS le cas échéant (refacturées au client
  si le contrat est TTC, ou supportées par le fournisseur si le contrat est HT marché)
- **Contribution tarifaire d'acheminement (CTA)** : pourcentage de la part fixe HT du TURPE
  (15 % pour les clients HTA-BT depuis le 1er février 2026)
- **Accise sur l'électricité** (ex-TICFE jusqu'au 31 déc. 2021) : tarif normal 26,58 €/MWh
  pour les clients > 36 kVA (PME et HP) ; tarifs réduits possibles sur justification
  (industries électro-intensives, data centers, double usage, transport guidé)
- **TVA** : 20 % sur l'ensemble de la facture depuis le 1er août 2025 (LFI 2025, art. 20)

??? warning "Source à vérifier — Structure de la facture : contribution capacité et TURPE"
    Pistes :

    - **CRE — Guide des bonnes pratiques de comparaison des offres** : aborde la
      structure standard d'une facture de fourniture et les modalités de présentation
      de chaque composante (prix fixe vs ligne séparée pour la capacité).
    - **Arrêté du 18 mars 2026 portant règles du mécanisme de capacité, art. I.4** :
      modalités de facturation de la Quote-Part de Contribution (incluse dans le prix
      ou refacturée en ligne dédiée).
    - **enedis-documentation — Enedis-MOP-CF_043e, §7.8** : structure de la facture
      TURPE transmise au fournisseur et modalités de refacturation au client (HT marché
      ou TTC selon le type de contrat).

??? quote "Source — ecologie-gouv/guide-fiscalite-energies · § I.1 TVA · § I.2 CTA · § II.1 Accise"
    > Depuis le 1er août 2025 [...] le taux normal de TVA s'applique sur toute la facture,
    > quelle que soit la puissance souscrite. / L'arrêté du 28 janvier 2026 [...] a abaissé
    > les taux de CTA [...] Autres consommateurs raccordés aux réseaux publics de distribution
    > d'électricité : 15 %. / L'accise sur l'électricité est acquittée par les fournisseurs
    > d'électricité, sur la base des quantités d'électricité livrées aux consommateurs finals
    > (articles L. 312-13 et L. 312-89 du CIBS).

??? quote "Source — cre-guide-bonnes-pratiques · Les taxes *(terminologie pré-2022)*"
    > « Les taxes et contributions payées sur la facture d'électricité sont la contribution
    > tarifaire d'acheminement (CTA), la taxe intérieure sur la consommation finale
    > d'électricité (TICFE) et taxe sur la valeur ajoutée (TVA). Le niveau de ces taxes
    > est identique pour tous les fournisseurs. La CRE appelle les consommateurs à être
    > attentifs aux taux réduits qui leur sont applicables selon leur code NAF. »

---

## Ajustements et régularisations

**Ajustement sur index réels :** pour les sites estimés (non télérelevés), une
régularisation est émise lors de la réception des index réels d'Enedis. Elle peut
être positive (sous-facturation) ou négative (avoir). Enedis distingue à cet effet les
données issues de relevés ou d'estimations **cycliques** et **événementielles**.

??? quote "Source — enedis-documentation · Enedis-MOP-CF_043e — §3.2 Nature des données mises à disposition"
    > - des données de comptage issues de relevés ou d'estimations cycliques ;
    > - des données de comptage issues de relevés ou d'estimations événementielles, en
    >   fonction des événements impactant la vie du Contrat Unique.

**Correction de données SGE :** en cas de dysfonctionnement du comptage (ou de fraude
constatée), Enedis informe le client de son évaluation rectificative. Sans réponse du
client dans un **délai de 30 jours calendaires**, l'évaluation est tacitement validée et
Enedis procède à la rectification. Une **facture rectificative** est alors émise, dont le
recouvrement incombe au fournisseur dans le cadre du Contrat Unique.

??? quote "Source — enedis-documentation · Enedis-MOP-CF_043e — §3.2.4.1 Correction sur le calcul de la consommation par différence d'index"
    > Le GRD informe le Client de l'évaluation des consommations à rectifier. Cette
    > évaluation est faite par comparaison avec des périodes similaires de consommation du
    > PDL concerné ou avec celles de PDL présentant des caractéristiques de consommation
    > comparables. [...] Sans réponse du Client à la proposition d'évaluation dans un délai
    > de 30 jours calendaires, l'évaluation produite est considérée comme validée et le GRD
    > procède à la rectification.
    >
    > Les données corrigées constituent alors les données de comptage d'énergie active
    > soutirée par le Point de Livraison faisant foi pour l'élaboration de la facture
    > adressée par le GRD au Fournisseur.
    >
    > Dans le cadre de l'exécution du Contrat Unique, le Fournisseur est chargé du
    > recouvrement de la facture rectificative.

**Contestation des factures :** toute contestation du fournisseur ou du GRD sur les
factures émises dans le cadre du contrat GRD-F se prescrit dans un **délai de 5 ans**
à compter de la date d'exigibilité de la facture. Cette prescription ne peut être
opposée au fournisseur si le client a valablement exercé sa propre contestation dans
ses délais légaux.

??? quote "Source — enedis-documentation · Enedis-MOP-CF_043e — §7.8.4 Délais de contestation"
    > Toute contestation du Fournisseur ou du GRD sur les factures émises dans le cadre
    > du présent contrat se prescrit dans un délai de 5 ans à compter de la date
    > d'exigibilité de la facture conformément à l'article 2224 du Code civil.
    >
    > Aucune application de la prescription ne saurait conduire le Fournisseur à supporter
    > les conséquences d'une contestation de la part d'un Client qui l'aurait valablement
    > exercée dans les conditions prévues par les règles légales en matière de prescription.

**Changement de TURPE en cours de contrat :** les évolutions tarifaires (au 1er août
et au 1er février) s'appliquent dès leur date d'entrée en vigueur sur la facturation,
indépendamment de la date de signature du contrat client.

??? quote "Source — cre-deliberations · TURPE 7 HTA-BT (Délibération n°2025-40) — Niveau du Tarif · Évolution du TURPE 7 HTA-BT"
    > La présente délibération définit le TURPE 7 HTA-BT, qui entrera en vigueur le 1er
    > août 2025 pour une durée d'environ quatre ans.
    >
    > Les prochaines évolutions, sur la base des hypothèses actuellement connues, seront
    > proches de l'inflation au 1er août des années 2026, 2027 et 2028.

---

## Recouvrement

Le délai de paiement légal applicable aux clients professionnels est de **30 jours**
à compter de la date d'émission de la facture (ou 45 jours fin de mois selon les
conditions générales), conformément à l'article L441-10 du Code de commerce. Des
pénalités de retard sont applicables de plein droit.

??? warning "Source à vérifier — Délais de paiement et pénalités de retard"
    Piste :

    - **Code de commerce, art. L. 441-10** (cité dans le texte) — source légale de référence
      sur les délais de paiement inter-entreprises ; à ajouter dans la base locale pour
      permettre une citation formelle. Texte disponible sur Légifrance.

La gestion des impayés, des cautions et dépôts de garantie exigés à la contractualisation,
et du contentieux relève du processus [Risques financiers](../risques-financiers/index.md#risque-credit-client).

Pour les clients multi-sites, le contrat peut distinguer différents **lots**,
caractérisés par le nombre de sites, les segments associés et leurs consommations
prévisionnelles, ce qui structure le périmètre de facturation. La gestion des PDL
correspondants est décrite dans
[Gestion de périmètre](../gestion-perimetre/index.md#entreessorties-de-pdl-clients-multi-sites).

??? quote "Source — cre-guide-bonnes-pratiques · Définition du périmètre de consommation (multi-sites)"
    > Pour les clients « multisites », les contrats peuvent également distinguer différents
    > lots qui sont caractérisés par le nombre de sites, les segments associés et leurs
    > consommations prévisionnelles.
