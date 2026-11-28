# US-08 — Calculer le prix final d'une location

En tant qu'agent de comptoir, je veux obtenir le prix final d'une location au moment du retour afin de facturer au client les journées et les kilomètres supplémentaires éventuels.

**Priorité :** Must

**Exigences liées :** REQ-F-08, RM-06, RM-07, RM-10, RM-13, RM-14

## Critères d'acceptation

- Étant donné qu'un client a loué une voiture pendant 2 jours comptés et a parcouru 450 km, quand je calcule le prix final, alors le système compte 400 km inclus et facture les 50 km supplémentaires à 0,300 DT par kilomètre, soit 15 DT de frais kilométriques.
- Étant donné qu'une location devait durer exactement 24 heures mais que le retour a lieu après 24 heures et 1 minute, quand le système calcule le prix final, alors il compte 2 jours car toute journée commencée est due.
- Étant donné qu'un retard entraîne une journée supplémentaire commencée, quand le système calcule le prix final, alors il ajoute le tarif journalier correspondant à cette journée supplémentaire.
- Étant donné qu'un client bénéficie de la remise de 10 % sur les journées de location, quand le système calcule les frais kilométriques, alors cette remise ne s'applique pas aux kilomètres supplémentaires.

## Questions ouvertes

- Comment le système doit-il présenter le détail du prix final au client ?
- En cas de retour anticipé, le prix initial est-il conservé ou recalculé ?
