# US-09 — Ajouter une voiture au parc

En tant qu'agent de comptoir, je veux ajouter une voiture au parc de l'agence afin que cette voiture puisse être prise en compte dans les futures réservations.

**Priorité :** Should

**Exigences liées :** REQ-F-09, RM-16, RM-17

## Critères d'acceptation

- Étant donné que je dispose des informations d'une nouvelle voiture, quand je saisis son immatriculation et sa catégorie, alors le système enregistre cette voiture dans le parc de l'agence.
- Étant donné qu'une voiture possède déjà une immatriculation enregistrée, quand je tente d'ajouter une autre voiture avec la même immatriculation, alors le système refuse l'ajout et indique que cette voiture existe déjà.
- Étant donné qu'une voiture vient d'être ajoutée au parc, quand un client recherche une voiture de sa catégorie, alors cette voiture peut être prise en compte dans la recherche de disponibilité si elle n'est ni en entretien ni retirée.

## Questions ouvertes

- Quelles autres informations doivent être enregistrées lors de l'ajout d'une voiture (marque, modèle, année, etc.) ?
- L'ajout d'une voiture est-il réservé à l'agent de comptoir ou le préparateur peut-il également le faire ?
