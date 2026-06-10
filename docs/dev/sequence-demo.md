# Diagrammes de séquence — Démo

Page de test pour le plugin `sequence`. Les blocs ` ```sequence ` sont rendus en SVG inline.

## Exemple complet : cycle de vie fournisseur

```sequence
actors:
  - id: C
    label: Client
  - id: F
    label: Fournisseur
  - id: G
    label: GRD
  - id: B
    label: Bourse
  - id: R
    label: RTE

phases:
  - id: P1
    label: Contractualisation
    messages:
      - from: C
        to: F
        label: "Demande d'offre"
        data: [infos PDL, profil de conso]
      - from: F
        to: C
        label: Offre tarifaire + contrat
        data: [prix, durée, conditions]
        style: return
      - from: C
        to: F
        label: Contrat signé

  - id: P2
    label: Rattachement réseau
    messages:
      - from: F
        to: G
        label: Demande de rattachement
        data: [MES, changement fournisseur]
      - from: G
        to: F
        label: Confirmation de rattachement
        style: return

  - id: P3
    label: Achats en bourse
    note: boucle quotidienne J-1
    loop: true
    messages:
      - from: F
        to: B
        label: "Ordres d'achat"
        data: [volume MWh, "prix €/MWh", créneaux horaires]
      - from: B
        to: F
        label: Confirmation transaction
        style: return
      - from: B
        to: R
        label: Confirmation transaction
        data: [volume alloué par fournisseur]
        style: return

  - id: P4
    label: Facturation client
    note: mensuelle
    messages:
      - from: G
        to: F
        label: Données de comptage
        data: [index, courbes de charge, estimations]
      - from: F
        to: C
        label: Facture
        data: ["conso réelle × tarif contractuel + acheminement"]
      - from: C
        to: F
        label: Paiement
        style: financial

  - id: P5
    label: Équilibrage et écarts
    note: mensuel / annuel
    messages:
      - from: G
        to: R
        label: Estimations conso par PDL
        data: [courbes de charge agrégées par fournisseur]
      - from: R
        to: R
        label: Calcul du bilan fournisseur
        data: [achats bourse vs conso réelle]
        style: self
      - from: R
        to: F
        label: Facture des écarts
        data: ["mécanisme d'ajustement, prix écarts €/MWh"]
      - from: F
        to: R
        label: Paiement des écarts
        style: financial
```

## Exemple minimal

```sequence
actors:
  - id: A
    label: Système A
  - id: B
    label: Système B

phases:
  - id: P1
    label: Échange simple
    messages:
      - from: A
        to: B
        label: Requête
      - from: B
        to: A
        label: Réponse
        style: return
```

## Rendu d'erreur

Un bloc invalide affiche un message d'erreur sans casser la page :

```sequence
actors: []
phases: []
```
