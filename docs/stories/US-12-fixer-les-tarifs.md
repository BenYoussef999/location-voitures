# US-12 — Fixer les tarifs journaliers

En tant que responsable de l'agence, je veux fixer le tarif journalier de chaque catégorie afin que les prix annoncés aux clients restent à jour.

**Priorité :** Should

**Exigences liées :** REQ-F-13, RM-05, RM-18

## Critères d'acceptation

- Étant donné que je suis le responsable de l'agence, quand je modifie le tarif journalier d'une catégorie, alors le système enregistre le nouveau tarif.
- Étant donné qu'un utilisateur qui n'est pas le responsable tente de modifier un tarif, quand il valide sa modification, alors le système refuse l'opération.
- Étant donné qu'un tarif a été modifié, quand le système calcule le prix d'une nouvelle réservation dans cette catégorie, alors il utilise le tarif journalier enregistré applicable à cette réservation.

## Questions ouvertes

- Un nouveau tarif s'applique-t-il uniquement aux nouvelles réservations ou également aux réservations déjà confirmées ?
