# US-01 — Voir les catégories de voitures disponibles

En tant que client, je veux voir les catégories de voitures disponibles sur une période donnée afin de choisir la catégorie que je vais réserver.

**Priorité :** Must

**Exigences liées :** REQ-F-01, REQ-F-16, RM-12, RM-16

## Critères d'acceptation

- Étant donné qu'au moins une voiture d'une catégorie est disponible pendant toute la période demandée, quand je consulte les catégories disponibles pour cette période, alors cette catégorie apparaît dans la liste.
- Étant donné que toutes les voitures de la catégorie B sont déjà réservées du 10 au 12 décembre 2026, quand je cherche les catégories disponibles du 10 au 12 décembre 2026, alors la catégorie B n'apparaît pas dans la liste.
- Étant donné qu'une voiture est en entretien ou marquée comme retirée, quand je consulte les catégories disponibles pour une période qui chevauche cette indisponibilité, alors cette voiture n'est pas comptée comme disponible.

## Questions ouvertes

- Aucune question bloquante identifiée à ce stade.
