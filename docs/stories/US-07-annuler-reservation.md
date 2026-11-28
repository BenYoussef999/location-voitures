# US-07 — Annuler une réservation

En tant qu'agent de comptoir, je veux annuler une réservation afin de libérer la voiture réservée lorsqu'une annulation est demandée à l'agence.

**Priorité :** Could

**Exigences liées :** REQ-F-07

## Critères d'acceptation

- Étant donné qu'une réservation est confirmée et que le client demande son annulation à l'agence, quand je sélectionne cette réservation et que je confirme l'annulation, alors le système enregistre son statut comme « annulée ».
- Étant donné qu'une réservation est annulée, quand un autre client recherche une voiture de la même catégorie pour une période compatible, alors la voiture peut être proposée si elle est disponible et respecte les règles de disponibilité.
- Étant donné qu'une réservation est déjà annulée, quand je tente de l'annuler une deuxième fois, alors le système indique qu'elle est déjà annulée.

## Questions ouvertes

- L'annulation entraîne-t-elle des frais ?
- Existe-t-il un délai limite pour annuler une réservation ?
- Une réservation annulée donne-t-elle lieu à un remboursement ?
