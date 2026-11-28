# US-03 — Voir le prix d'une location

En tant que client, je veux connaître le prix de ma location avant de la confirmer afin de savoir ce que je vais payer.

**Priorité :** Must

**Exigences liées :** REQ-F-03, RM-05, RM-06, RM-07, RM-08, RM-09, RM-10, RM-11, RM-13, RM-14

## Critères d'acceptation

- Étant donné que je réserve une voiture de catégorie B pour 2 jours comptés au tarif de 120 DT par jour, quand le système affiche le prix avant confirmation, alors le prix des jours est de 240 DT.
- Étant donné que je réserve une voiture de catégorie B pour 7 jours comptés, quand le système affiche le prix avant confirmation, alors il applique la remise de 10 % sur les jours et affiche 756 DT.
- Étant donné que je réserve une voiture le vendredi à partir de 17h00 et que le retour est prévu au plus tard le lundi suivant à 09h00, quand le système affiche le prix, alors il applique le forfait week-end de 2 jours au maximum.
- Étant donné que le prix est affiché avant la confirmation, quand le système présente le montant, alors il précise que le calcul suppose un retour à la date et à l'heure prévues et que les kilomètres supplémentaires seront calculés et payés au retour.

## Questions ouvertes

- Le montant d'une remise exceptionnelle porte-t-il uniquement sur le prix des jours ou également sur les kilomètres supplémentaires ? La règle de non-cumul avec la remise de 10 % est déjà définie.
- En cas de retour anticipé, le prix annoncé est-il conservé ou recalculé ?
