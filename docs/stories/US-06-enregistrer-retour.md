# US-06 — Enregistrer le retour d'une voiture

En tant qu'agent de comptoir, je veux enregistrer le retour d'une voiture par un client afin de mettre à jour les informations de la location et de permettre le calcul du prix final.

**Priorité :** Must

**Exigences liées :** REQ-F-06, REQ-F-08, RM-06, RM-10, RM-13, RM-14

## Critères d'acceptation

- Étant donné qu'une voiture a été retirée par un client, quand celui-ci la retourne et que j'enregistre la date, l'heure et le kilométrage au retour, alors le système conserve ces informations dans la location correspondante.
- Étant donné que le kilométrage au retrait est de 10 000 km, quand j'enregistre un retour avec un kilométrage de 10 450 km, alors le système calcule que le client a parcouru 450 km.
- Étant donné que le retour dépasse l'heure prévue de plus de 2 heures, quand j'enregistre le retour, alors le système identifie le retard afin d'appliquer la règle de perte de la remise de 10 % sur les réservations faites pendant les 90 jours suivants.

## Questions ouvertes

- Le système doit-il permettre d'enregistrer un retour effectué avant la date prévue ?
- Que se passe-t-il si le kilométrage enregistré au retour est inférieur à celui du retrait ?
