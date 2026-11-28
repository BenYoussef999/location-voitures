# US-11 — Marquer une voiture comme retirée

En tant qu'agent de comptoir, je veux marquer une voiture comme retirée du parc afin qu'une voiture vendue ne soit plus proposée à la location tout en conservant son historique.

**Priorité :** Could

**Exigences liées :** REQ-F-12, RM-16, RM-17

## Critères d'acceptation

- Étant donné qu'une voiture du parc a été vendue, quand je la marque comme retirée, alors le système modifie son état en « retirée ».
- Étant donné qu'une voiture est marquée comme retirée, quand un client recherche une voiture disponible dans sa catégorie, alors cette voiture n'apparaît pas parmi les voitures disponibles.
- Étant donné qu'une voiture est marquée comme retirée, quand je consulte le parc de l'agence, alors ses informations restent enregistrées dans le système et ne sont pas supprimées.

## Questions ouvertes

- La règle REQ-F-12 attribue cette action à l'agent de comptoir ; faut-il également autoriser le responsable à effectuer cette action ?
