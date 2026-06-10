# Briques de coûts

Le prix facturé au client pour la fourniture d'électricité est la somme de plusieurs
composantes, dont certaines relèvent de la stratégie du fournisseur (part énergie, marge)
et d'autres sont réglementées et identiques pour tous les fournisseurs (TURPE, taxes). La
compréhension de chaque brique est nécessaire pour construire les offres (pricing), suivre
les marges en cours de contrat, et vérifier la facturation des entités externes (GRD, État).

---

## Décomposition du prix

Le prix de fourniture facturé au client se compose de plusieurs briques, que le
fournisseur agrège généralement en un prix unitaire en €/MWh (proportionnel à la
consommation), parfois complété d'une part fixe (abonnement) :

| Brique | Nature | Homogène entre fournisseurs ? |
|---|---|---|
| [Part énergie](part-energie.md) | Coûts d'approvisionnement (marché à terme, spot) | Non — stratégie de couverture |
| [Contribution au mécanisme de capacité](contribution-capacite.md) | Obligation mécanisme de capacité (heures de pointe) | Variable selon hypothèses |
| [CEE](cee.md) | Obligation triennale des fournisseurs obligés | Coefficient identique ; prix d'achat variable |
| [Garanties d'origine](garanties-dorigine.md) | Offre verte uniquement ; marché GO | Non |
| Coûts commerciaux et marge | Service client, trésorerie, primes de risque | Non |
| [TURPE](turpe.md) | Tarif fixé par la CRE | **Oui** — identique pour tous |
| [CTA](cta.md) | Contribution tarifaire d'acheminement | **Oui** |
| [Accise sur l'électricité](accise.md) | Accise sur les énergies (CIBS) | **Oui** — sauf tarifs réduits |
| [TVA](tva.md) | Taxe sur la valeur ajoutée | **Oui** |

Les briques TURPE et taxes étant identiques pour tous les fournisseurs, la comparaison des
offres doit s'effectuer sur des bases homogènes (avec ou sans TURPE/taxes).

??? quote "Source — cre-guide-bonnes-pratiques · Le prix de la fourniture d'électricité"
    > Le prix de la fourniture [...] correspond à la somme de plusieurs coûts :
    > - les coûts d'approvisionnement en électricité des fournisseurs, ou « part énergie » ;
    > - les coûts d'approvisionnement en garanties de capacité ;
    > - les coûts commerciaux des fournisseurs (service clients, etc.) ;
    > - la marge des fournisseurs ;
    > - les éventuels autres coûts (notamment les Certificats d'Économie d'Énergie (CEE)
    >   et les garanties d'origine).
    > Ce prix est proportionnel à la consommation [...]. les fournisseurs communiquent,
    > dans les contrats, sur un prix unitaire en €/MWh qui englobe les différents coûts
    > du fournisseur.
