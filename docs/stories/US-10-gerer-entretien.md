# US-10 — Mettre une voiture en entretien et la remettre en service

En tant que préparateur, je veux mettre une voiture en entretien pour une période donnée et la remettre en service après cette période afin d'éviter qu'une voiture indisponible soit attribuée à un client.

**Priorité :** Should

**Exigences liées :** REQ-F-10, REQ-F-11, RM-16

## Critères d'acceptation

- Étant donné qu'une voiture appartient au parc de l'agence, quand je la mets en entretien du 14 au 16 décembre 2026 inclus, alors le système enregistre cette période et considère la voiture comme indisponible pendant ces trois jours.
- Étant donné qu'une voiture est en entretien du 14 au 16 décembre 2026 inclus, quand un client demande une réservation couvrant le 15 décembre, alors cette voiture n'est pas proposée.
- Étant donné qu'une voiture a terminé son entretien, quand je la remets en service, alors le système met à jour son état et elle peut être prise en compte dans les prochaines réservations, sous réserve de sa disponibilité.

## Questions ouvertes

- Le préparateur doit-il saisir un motif ou une description de l'entretien ?
- La remise en service peut-elle être effectuée avant la date de fin d'entretien prévue ?
