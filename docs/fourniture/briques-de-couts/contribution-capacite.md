# Contribution au mécanisme de capacité

Coût lié au mécanisme de capacité, répercuté aux fournisseurs en proportion de la
consommation de leur portefeuille pendant les heures de pointe. La nature de la brique
a changé en 2026 : d'un achat de garanties de capacité sur le marché (AL 2017-2026),
elle est devenue une contribution (taxe) collectée par RTE (PL 2026-2036).

!!! warning "Brique en transition (2026)"
    Le mécanisme de capacité a changé de nature à partir de la saison 2026-2036. Cette brique
    se lit en deux régimes : l'**achat de garanties de capacité** (régime historique, saisons
    AL 2017-2026) puis la **Quote-Part de Contribution collectée par RTE** (nouveau mécanisme,
    saisons PL 2026-2036).

## Principes

Le mécanisme de capacité vise à assurer la sécurité d'approvisionnement en incitant les
acteurs à disposer de capacités disponibles lors des périodes de tension. Son coût est
répercuté aux fournisseurs en proportion de la consommation de leur portefeuille pendant
les périodes de pointe.

??? quote "Source — rte-offres-service/nouveau-mecanisme-capacite · Répercussion du coût"
    > Le coût de la contractualisation des engagements de disponibilité des capacités est
    > répercuté aux fournisseurs et aux consommateurs s'approvisionnant directement sur le
    > marché de gros (et des gestionnaires de réseaux pour leurs pertes) à hauteur de leur
    > consommation lors des périodes de tension, via une taxe collectée par RTE.

---

## Régime historique — Achat de garanties de capacité (AL 2017-2026)

### Principes

Le fournisseur, en tant qu'« acteur obligé », s'approvisionnait en garanties de capacité
(GC) sur le marché pour couvrir son portefeuille en période de pointe (heures PP1 publiées
par RTE).

### Formule de calcul

Prix unitaire (€/MWh) = obligation de capacité × prix d'achat des GC ÷ volume total de
consommation du client

L'obligation dépend de la consommation pendant les **heures PP1** ; le prix résulte des
enchères EPEX Spot.

??? quote "Source — cre-guide-bonnes-pratiques · Le prix des garanties de capacité (régime historique)"
    > Le prix unitaire des garanties de capacité de l'offre, en €/MWh correspond au
    > produit de l'obligation de capacité par le prix d'achat des garanties de capacité
    > rapporté au volume total de consommation du client. Les obligations de garanties de
    > capacité sont calculées pour un fournisseur en fonction de la consommation de son
    > portefeuille pendant les périodes de pointe (heures PP1 publiées par RTE) [...]. Le
    > prix d'achat des garanties de capacité [...] dépend souvent du prix résultant des
    > enchères des garanties de capacité organisées par EPEXSPOT.

### À qui le montant est payé

Vendeurs de garanties de capacité sur les enchères EPEX Spot (producteurs, gestionnaires
d'effacement, autres acteurs obligés excédentaires).

??? warning "Source à vérifier — Participants aux enchères de GC"
    Piste :

    - **Décret n°2012-1405 du 14 décembre 2012** relatif au mécanisme de capacité + **arrêté
      du 22 janvier 2015** portant règles du mécanisme de capacité historique (AL 2017-2026) :
      définissent les catégories d'acteurs habilités à vendre des GC (capacitaires, acteurs
      d'effacement, obligés excédentaires) et les règles des enchères EPEX Spot.

### Données d'entrée nécessaires au calcul

- Consommation du portefeuille pendant les **heures PP1** (définies et publiées par RTE)
- Prix des GC sur les enchères EPEX Spot (cotations forward disponibles)
- Coefficient d'obligation appliqué par RTE au périmètre du fournisseur

### Temporalité du calcul

L'obligation de capacité définitive n'est connue qu'après la réalisation des heures PP1 ;
le prix des GC fluctue jusqu'aux dernières enchères. Une estimation est possible au pricing
sur la base des cotations forward des GC.

??? warning "Source à vérifier — Cotations forward des garanties de capacité"
    Piste :

    - **CRE — Guide des bonnes pratiques** — pratiques de pricing et d'estimation des coûts
      de mécanisme de capacité pour les contrats à prix fixe.
    - Cotations forward disponibles sur **EPEX Spot** (plateforme de marché des GC).

### Temporalité de la facturation et besoin de trésorerie

Le coût était inclus dans le prix contractuel du fournisseur (€/MWh). Les GC étaient
acquises progressivement sur le marché au fil des années de livraison.

??? warning "Source à vérifier — Modalités d'acquisition progressive des GC"
    Piste :

    - **Règles du mécanisme de capacité historique** (arrêté du 22 janvier 2015 et ses
      modifications) — définissent les délais d'acquisition des GC (années de livraison,
      fenêtres d'enchères) et les modalités de couverture des obligations.

### Traitement contractuel / répercussion client

- **Offre fixe** : estimé au pricing et inclus dans le prix €/MWh ; le fournisseur supportait
  le risque d'écart entre l'estimation et le coût réel d'acquisition des GC.
- **Offre pass-through** (moins courant) : le coût réel des GC était refacturé au client.

??? warning "Source à vérifier — Pratiques contractuelles de répercussion des GC"
    Piste :

    - **CRE — Guide des bonnes pratiques** — traite des modalités de répercussion des
      composantes variables du prix (dont les coûts de capacité) dans les contrats à prix
      fixe ou indexé.

### Mécanisme de régularisation

Pas de mécanisme de régularisation standardisé entre le fournisseur et le client sur ce
poste : la régularisation des obligations se faisait au niveau du périmètre de
responsabilité auprès de RTE.

??? warning "Source à vérifier — Régularisation des obligations de capacité historiques"
    Piste :

    - **Règles du mécanisme de capacité historique** (arrêté du 22 janvier 2015) + **offres
      de service RTE** relatives au mécanisme de capacité AL 2017-2026 : précisent les
      modalités de régularisation des obligations de capacité entre acteurs obligés et RTE.

### Risques fournisseur

- **Risque prix** : le prix des GC sur les enchères pouvait s'écarter de l'estimation au
  pricing.
- **Risque de volume** : une consommation PP1 supérieure aux prévisions augmentait
  l'obligation de capacité.

---

## Nouveau mécanisme — Quote-Part de Contribution (PL 2026-2036)

### Principes

Le fournisseur n'achète plus de garanties de capacité : il devient **contributeur** et
acquitte une Quote-Part de Contribution assise sur la consommation de son portefeuille
pendant les **Périodes de Pointe** (signal PP unique défini par RTE). Cette contribution
est collectée directement par RTE.

### Formule de calcul

$$\text{Quote-Part}(\text{Contributeur, PL}) = \text{Quotient}(\text{PL}) \times P_{\text{réf}}(\text{Contributeur, PL})$$

avec :

$$\text{Quotient}(\text{PL}) = \frac{\text{Coût total du mécanisme (PL)}}{\sum_{\text{Contributeurs}} P_{\text{réf}}^{\text{estimée}}}$$

La **Puissance de Référence** ($P_{\text{réf}}$) représente la consommation du portefeuille
du contributeur pendant les Périodes de Pointe, calculée par les gestionnaires de réseau
à partir des courbes de charge télérelevées et des profils. Deux versions :

- **Estimée** (calculée avant la PL, sur la base de la PL précédente) : base de la
  facturation provisionnelle
- **Définitive** (calculée après la PL sur données réelles) : base de la régularisation

??? quote "Source — legifrance-code-energie/arrete-meca-capacite-2026 · Art. I.3 — Quotient"
    > Le Quotient pour une PL, exprimé en euro par mégawatt (€/MW), est calculé comme le
    > coût total du Mécanisme de Capacité de la PL divisé par la Puissance de Référence de
    > l'ensemble des Contributeurs estimée en amont de la PL, sur la base des données de
    > consommation de la PL précédente.

??? quote "Source — legifrance-code-energie/arrete-meca-capacite-2026 · Art. I.4.1 — Quote-Part estimée"
    > La Quote-Part de Contribution estimée de la taxe attribuée à chaque Contributeur est
    > calculée par RTE en amont de la PL proportionnellement à la Puissance de Référence de
    > son périmètre estimée sur la PL précédente :
    > Quote-part_estimée(Contributeur, PL) = Quotient(PL) × P_réf_estimée(Contributeur, PL)

### À qui le montant est payé

À **RTE** (gestionnaire du réseau de transport), qui collecte la contribution pour financer
les engagements de disponibilité contractualisés dans le cadre du mécanisme de capacité.

??? quote "Source — rte-offres-service/nouveau-mecanisme-capacite · Répercussion du coût"
    > [...] via une taxe collectée par RTE.

### Données d'entrée nécessaires au calcul

- Consommation du portefeuille pendant les **Périodes de Pointe** (PP définies et publiées
  par RTE)
- Coût total du mécanisme pour la saison de livraison (publié par RTE)
- Puissance de Référence du périmètre (calculée par les GR à partir des courbes de charge
  et profils)

### Temporalité du calcul

- Le **Quotient** est calculé par RTE avant chaque Période de Livraison (PL), sur la base
  du coût total du mécanisme et des $P_{\text{réf}}$ estimées de la PL précédente.
- La **Quote-Part définitive** n'est connue qu'après la PL, sur la base de la
  $P_{\text{réf}}$ définitive.
- Au **pricing** d'un contrat couvrant une PL future, ni le Quotient ni la $P_{\text{réf}}$
  définitive ne sont connus : une estimation est nécessaire à partir du coût indicatif du
  mécanisme et des hypothèses de consommation PP du client.

??? warning "Source à vérifier — Coût indicatif du mécanisme disponible au pricing"
    Piste :

    - **RTE — Offres de service / Nouveau mécanisme de capacité** (source déjà dans la base) :
      vérifier si RTE publie un coût indicatif prévisionnel du mécanisme permettant aux
      fournisseurs d'estimer le Quotient lors du pricing de contrats couvrant des PL futures.

### Temporalité de la facturation et besoin de trésorerie

RTE émet au moins **2 appels partiels** par PL pendant la PL, répartis au prorata du
nombre de jours PP par année civile. Une **régularisation** sur base définitive intervient
après la PL.

Le fournisseur facture le client selon les modalités contractuelles (prix inclus ou ligne
dédiée). En contrat à prix fixe, le fournisseur supporte l'écart entre l'estimation au
pricing et la Quote-Part définitive. Le décalage entre les appels RTE et la facturation
client peut créer un besoin de trésorerie transitoire.

??? warning "Source à vérifier — Besoin de trésorerie lié au décalage appels RTE / facturation client"
    Piste :

    - **Arrêté du 18 mars 2026, art. I.4** (déjà cité) — fixe la périodicité des appels
      partiels RTE. Le besoin de trésorerie résultant du décalage avec la facturation client
      relève de l'analyse opérationnelle interne ; aucune source externe ne le chiffre
      directement.

### Traitement contractuel / répercussion client

- **Offre fixe** : la contribution est estimée au pricing et incluse dans le prix €/MWh ;
  le fournisseur supporte le risque d'écart entre estimation et réalité.
- **Offre pass-through** : la Quote-Part définitive (après régularisation RTE) est
  refacturée au client, lui transférant le risque de volume PP.

??? warning "Source à vérifier — Clause pass-through dans les contrats nouveaux mécanisme"
    Piste :

    - **RTE — Offres de service / Nouveau mécanisme de capacité** : vérifier si RTE précise
      les modalités de répercussion de la Quote-Part aux clients finaux dans ses
      documentations de marché.

### Mécanisme de régularisation

RTE régularise la contribution après la PL sur la base de la $P_{\text{réf}}$ définitive.
La régularisation côté client dépend des conditions contractuelles : elle n'est
systématique qu'en cas de clause pass-through explicite.

### Risques fournisseur

- **Risque de volume PP** : une consommation réelle pendant les PP supérieure à l'estimation
  augmente la $P_{\text{réf}}$ définitive et donc la Quote-Part à acquitter auprès de RTE.
- **Risque de Quotient** : le coût total du mécanisme, qui détermine le Quotient, peut
  différer des estimations disponibles au moment du pricing.
- **Risque de trésorerie** : les appels partiels RTE interviennent en cours de PL, avant
  que la facturation client sur la même période ne soit soldée.

??? warning "Source à vérifier — Quantification du risque de trésorerie"
    Piste :

    - Ce risque découle directement de la structure de facturation décrite à l'art. I.4
      de l'arrêté du 18 mars 2026 (déjà cité). Sa quantification est propre à chaque
      fournisseur selon le profil de son portefeuille et ses conditions contractuelles.

## Références légales / réglementaires

- Arrêté du 18 mars 2026 portant règles du mécanisme de capacité (saisons 2026-2036),
  art. I.3 et I.4
- Offres de service RTE — Nouveau mécanisme de capacité

Voir [Obligations](../obligations/index.md#mecanisme-de-capacite-obligation-fournisseur) pour
les démarches de déclaration Contributeur et la gestion du périmètre.
