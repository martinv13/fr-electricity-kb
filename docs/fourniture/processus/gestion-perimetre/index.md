# Gestion des entrées/sorties dans le périmètre

Intégrer et retirer les **points de livraison (PDL)** du périmètre du fournisseur-RE :
mise en service à la signature (y compris changement de fournisseur), résiliation, et
ajustements en cours de contrat — tout en gardant la cohérence avec les données Enedis.
Tous les événements transitent par **SGE** via les flux du contrat GRD-F. Cas critique en
volume et en délai : les clients **multi-sites**. Voir
[Développement commercial](../developpement-commercial/index.md) pour la contractualisation
amont et [Facturation](../facturation/index.md) pour l'aval.

Entrées :

- mandat de représentation / liste des PDL à intégrer ou retirer ;
- données PDL Enedis (via SGE) ; demandes de résiliation client.

Sorties :

- PDL intégrés / retirés du périmètre RE ; index de début et de fin de contrat.

---

## Changement de fournisseur

Le changement de fournisseur est **opéré par Enedis** pour les sites raccordés à son réseau ;
les délais et formats d'échange sont définis dans le **contrat GRD-F** et exécutés via SGE,
sans interruption d'alimentation. Côté fournisseur entrant, il se matérialise par une **mise
en service fournisseur** (entrée d'un PDL, voir ci-dessous) ; côté fournisseur sortant, par
une résiliation. Traiter chaque changement comme une entrée/sortie de PDL standard.

---

## Entrées/sorties de PDL — Clients multi-sites

Pour un fournisseur gérant des clients avec un grand nombre de points de livraison
(collectivités, chaînes de distribution, exploitants de parcs industriels), la gestion
des entrées et sorties de PDL est un processus critique en volume et en délai. Le contrat
peut distinguer différents **lots** (par nombre de sites, segments, consommations
prévisionnelles), parfois assortis de clauses d'engagement du client encadrant sa
consommation par un « tunnel » de tolérance.

??? quote "Source — cre-guide-bonnes-pratiques · Définition du périmètre de consommation (multi-sites)"
    > Pour les clients « multisites », les contrats peuvent également distinguer différents
    > lots qui sont caractérisés par le nombre de sites, les segments associés et leurs
    > consommations prévisionnelles. La définition du périmètre de consommation s'accompagne,
    > dans certains cas [...], de clauses d'engagement du client sur son niveau de
    > consommation. La consommation prévisionnelle est alors encadrée par un « tunnel » de
    > tolérance.

### Vis-à-vis du client

**Entrée d'un PDL :**

- Réception du mandat de représentation ou de la liste des PDL à intégrer au contrat.
- Vérification de la cohérence des données PDL (numéro de PDL, puissance souscrite,
  domaine de tension, option tarifaire) avec les données Enedis via SGE.
- Confirmation au client de la date de prise en charge effective (date de mise en
  service fournisseur) et du prix applicable.

**Sortie d'un PDL :**

- Résiliation à l'échéance contractuelle ou anticipée (préavis selon contrat, en
  général 3 mois pour les clients professionnels).
- Émission d'une facture de clôture sur la base des index finaux transmis par Enedis.
- Restitution des données historiques de consommation au client sur demande.

**Ajustement en cours de contrat :**

- Ajout de nouveaux sites en cours d'année (avenant) : le prix peut être le même ou
  différent selon les conditions de marché au moment de l'avenant.
- Retrait de sites cédés ou fermés : nécessite une résiliation partielle et une
  régularisation TURPE.

### Vis-à-vis d'Enedis (GRD)

Tous les événements sur un PDL transitent par la plateforme **SGE** (Système de Gestion
des Échanges) via les flux standardisés du contrat GRD-F.

**Mise en service fournisseur (entrée) :**

1. Transmission du flux de demande de mise en service (`C15` ou équivalent) avec la
   date souhaitée.
2. Enedis confirme ou propose une date alternative selon les délais opérationnels.
3. Enedis effectue le relevé contradictoire et transmet les index de début de contrat.
4. Le PDL apparaît dans le périmètre du fournisseur dans les systèmes Enedis.

```sequence
actors:
  - id: C
    label: Client
  - id: F
    label: Fournisseur
  - id: G
    label: Enedis / SGE

phases:
  - id: P1
    label: Contractualisation
    note: délai ≥ 10 j ouvrés si marché public
    messages:
      - from: C
        to: F
        label: Liste des PDL à intégrer
        data: [numéros PDL, puissance souscrite, option tarifaire]
      - from: F
        to: G
        label: Vérification données PDL (SGE)
        data: [numéro PDL, domaine de tension]
      - from: G
        to: F
        label: Données PDL confirmées
        style: return
      - from: F
        to: C
        label: Offre + date de prise en charge
        data: ["prix €/MWh, date effective"]
        style: return
      - from: C
        to: F
        label: Contrat signé

  - id: P2
    label: Mise en service fournisseur (SGE)
    note: délai ≥ 3 mois recommandé
    messages:
      - from: F
        to: G
        label: Demande mise en service (flux C15)
        data: [date souhaitée, PDL]
      - from: G
        to: F
        label: Confirmation date effective
        data: [date confirmée ou alternative]
        style: return
      - from: G
        to: G
        label: Relevé contradictoire d'index
        style: self
      - from: G
        to: F
        label: Index de début de contrat
        data: [index relevé, date d'entrée]
        style: return
      - from: G
        to: F
        label: PDL intégré au périmètre RE
```

**Résiliation (sortie) :**

1. Transmission du flux de résiliation avec la date effective.
2. Enedis effectue le relevé final et transmet les index de fin de contrat.
3. La facture de clôture TURPE est émise par Enedis au fournisseur.

```sequence
actors:
  - id: C
    label: Client
  - id: F
    label: Fournisseur
  - id: G
    label: Enedis / SGE

phases:
  - id: P1
    label: Demande de résiliation
    note: préavis 3 mois (clients pro)
    messages:
      - from: C
        to: F
        label: Demande de résiliation
        data: [date souhaitée, PDL concernés]
      - from: F
        to: G
        label: Flux de résiliation (SGE)
        data: [date effective, PDL]

  - id: P2
    label: Clôture technique
    messages:
      - from: G
        to: G
        label: Relevé final d'index
        style: self
      - from: G
        to: F
        label: Index de fin de contrat
        data: [index relevé, date de sortie]
        style: return
      - from: G
        to: F
        label: Facture de clôture TURPE
        style: financial

  - id: P3
    label: Clôture commerciale
    messages:
      - from: F
        to: C
        label: Facture de clôture
        data: ["conso réelle × tarif", TURPE prorata]
        style: financial
      - from: F
        to: C
        label: Restitution données historiques (sur demande)
        data: [courbes de charge, index]
        style: return
```

**Points de vigilance multi-sites :**

- **Cohérence des données** : les données transmises par le client (adresse, référence)
  ne correspondent pas toujours au numéro de PDL exact dans les systèmes Enedis. Une
  phase de rapprochement est nécessaire avant toute demande SGE.
- **Délais** : les demandes en masse (>10 PDL simultanés) peuvent générer des
  temps de traitement Enedis plus longs ; planifier en amont.
- **Suivi des anomalies SGE** : traiter individuellement les flux rejetés par Enedis
  (données incorrectes, PDL inconnu, PDL déjà pris par un autre fournisseur).

- **CMDPS** : lors d'un changement de puissance souscrite en cours de contrat,
  vérifier la cohérence entre la puissance déclarée au contrat et celle configurée
  chez Enedis pour éviter des pénalités de dépassement.
