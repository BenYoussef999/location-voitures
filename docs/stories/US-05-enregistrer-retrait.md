# US-05 — Enregistrer le retrait d'une voiture

En tant qu'agent de comptoir, je veux enregistrer le retrait d'une voiture par un client afin de conserver les informations relatives au début de la location.

**Priorité :** Must

**Exigences liées :** REQ-F-05, RM-19

## Critères d'acceptation

- Étant donné qu'une réservation est confirmée, quand le client vient récupérer sa voiture et que j'enregistre la date, l'heure et le kilométrage du véhicule, alors le système conserve ces informations dans la location correspondante.
- Étant donné qu'une voiture est associée à une réservation confirmée, quand j'enregistre son retrait, alors le système associe les informations du retrait à cette réservation.
- Étant donné que le client vient récupérer sa voiture, quand le retrait est effectué, alors la caution est versée à ce moment-là.

## Questions ouvertes

- Quel est le montant de la caution ?
- Le système doit-il enregistrer le montant de la caution ou simplement son versement ?
