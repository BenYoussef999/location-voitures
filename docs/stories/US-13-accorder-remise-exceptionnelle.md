# US-13 — Accorder une remise exceptionnelle

En tant que responsable de l'agence, je veux accorder à un client une remise exceptionnelle avec un motif afin de faire un geste commercial justifié.

**Priorité :** Could

**Exigences liées :** REQ-F-14, RM-11

## Critères d'acceptation

- Étant donné que je suis le responsable de l'agence, quand j'accorde une remise exceptionnelle à un client, alors le système enregistre cette remise avec son motif.
- Étant donné qu'un utilisateur qui n'est pas le responsable tente d'accorder une remise exceptionnelle, quand il valide l'opération, alors le système la refuse.
- Étant donné que le responsable saisit une remise exceptionnelle supérieure à 15 %, quand il tente de la valider, alors le système refuse la remise.
- Étant donné qu'un client peut bénéficier à la fois de la remise exceptionnelle et de la remise de 10 %, quand le système calcule le prix, alors il n'additionne pas les deux remises et applique uniquement la plus élevée.

## Questions ouvertes

- La remise exceptionnelle porte-t-elle uniquement sur le prix des jours ou également sur les kilomètres supplémentaires ?
