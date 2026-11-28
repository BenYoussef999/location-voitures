# US-04 — Réserver une voiture pour un client au comptoir

En tant qu'agent de comptoir, je veux réserver une catégorie de voiture pour un client présent à l'agence afin de lui garantir une voiture pour la période souhaitée.

**Priorité :** Must

**Exigences liées :** REQ-F-04, REQ-F-16, RM-01, RM-02, RM-03, RM-04, RM-05, RM-06, RM-07, RM-08, RM-09, RM-10, RM-12, RM-15, RM-16

## Critères d'acceptation

- Étant donné qu'un client particulier remplit les conditions d'âge et d'ancienneté du permis et qu'une voiture de catégorie B est disponible pendant toute la période demandée, quand je réserve cette catégorie pour lui du 7 au 9 décembre 2026, alors la réservation est confirmée immédiatement et le prix annoncé est de 240 DT.
- Étant donné qu'aucune voiture de la catégorie A n'est disponible pendant toute la période demandée, quand je tente de réserver cette catégorie pour un client, alors le système refuse la réservation et indique qu'aucune voiture n'est disponible sur cette période.
- Étant donné qu'un client ne remplit pas les conditions d'âge ou d'ancienneté du permis, quand je tente d'effectuer une réservation pour lui, alors le système refuse la réservation.
- Étant donné qu'une voiture doit être rendue à 10h00, quand je tente de réserver cette même voiture pour un départ à 11h59, alors le système refuse la réservation car le délai minimal de 2 heures n'est pas respecté.

## Questions ouvertes

- Comment l'agent vérifie-t-il les justificatifs d'âge et de permis du client ?
- Comment l'agent identifie-t-il un nouveau client qui n'est pas encore enregistré ?
