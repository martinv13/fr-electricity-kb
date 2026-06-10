# Développement commercial

Acquisition de nouveaux producteurs : prospection, qualification, proposition de service,
signature du contrat d'agrégation et onboarding jusqu'à l'entrée du site dans le périmètre.

Périmètre : ce processus va de l'opportunité commerciale au site actif. Il ne couvre pas la
construction du prix de service (voir [Pricing](pricing.md)) ni l'entrée technique des
sites dans le périmètre RTE/GRD (voir [Gestion de périmètre](gestion-perimetre.md)).

Entrées :

- Opportunité commerciale (parc en développement, fin de contrat d'agrégation, appel
  d'offres producteur).
- Caractéristiques du parc : filière, puissance, point de raccordement, régime de soutien
  (OA, CR, marché).

Sorties :

- Contrat d'agrégation signé (service, rémunération, durée).
- Dossier transmis à la [gestion de périmètre](gestion-perimetre.md) pour l'entrée du site.

## Déroulement

```mermaid
flowchart TD
  OPP([Opportunité]) --> QUAL["Qualifier le parc<br/>filière, puissance, soutien"]
  QUAL --> REGIME{"Régime de soutien ?"}
  REGIME -- OA --> SVC["Cadrer le service<br/>portage RP/RE"]
  REGIME -- CR/Marché --> SVC2["Cadrer le service<br/>agrégation complète"]
  SVC --> PRICE["Construire l'offre — voir Pricing"]
  SVC2 --> PRICE
  PRICE --> NEGO["Négociation / réponse"]
  NEGO --> WIN{"Contrat signé ?"}
  WIN -- non --> LOST["Analyse de l'échec — voir Pilotage & marge"]
  WIN -- oui --> ONB["Onboarding — voir Gestion de périmètre"]
  ONB --> DONE([Site actif])
```

1. **Qualifier** le parc : filière, puissance, raccordement (RPT/RPD) et régime de soutien
   (OA, CR, marchand) — ces éléments déterminent le service et son prix.
2. **Cadrer le service** selon le régime : portage RP/RE seul (OA) ou agrégation complète
   (CR/marché, avec trading et optimisation du taux de capture).
3. **Construire l'offre** de service avec le [Pricing](pricing.md).
4. **Négocier** et signer le contrat d'agrégation (service, rémunération, durée,
   engagements).
5. **Lancer l'onboarding** : transmettre le dossier à la
   [gestion de périmètre](gestion-perimetre.md) pour l'entrée du site (déclarations RTE/GRD,
   contrat GRD-RE, tests SI).
6. **Alimenter le pilotage** : les opportunités perdues nourrissent l'analyse du
   [pilotage & marge](pilotage-marge.md).

Voir aussi : [Cadre contractuel](../obligations/cadre-contractuel.md) (conditions d'accès
RP/RE).
