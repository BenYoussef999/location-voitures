# Exigences — Location de voitures (v2)

## Exigences fonctionnelles

- **REQ-F-01** — Le système doit permettre à un client de consulter les catégories de voitures disponibles sur une période donnée. *(modifiée — R2)*
- **REQ-F-02** — Le système doit permettre à un client de réserver une catégorie ; le système lui attribue une voiture de cette catégorie libre sur toute la période. *(modifiée — R2)*
- **REQ-F-03** — Le système doit afficher au client le prix de la location au moment de la réservation. *(modifiée — R9, R10)*
- **REQ-F-04** — Le système doit permettre à un agent de comptoir de réserver pour un client présent, avec les mêmes règles qu'en ligne. *(nouvelle — R7)*
- **REQ-F-05** — Le système doit permettre à un agent de comptoir d'enregistrer le retrait d'une voiture (date, heure, kilométrage). *(modifiée — R4)*
- **REQ-F-06** — Le système doit permettre à un agent de comptoir d'enregistrer le retour d'une voiture (date, heure, kilométrage). *(modifiée — R4)*
- **REQ-F-07** — Le système doit permettre à un agent de comptoir d'annuler une réservation. *(modifiée — R4)*
- **REQ-F-08** — Le système doit calculer le prix final au retour (journées supplémentaires dues au retard, kilomètres). *(nouvelle — R9)*
- **REQ-F-09** — Le système doit permettre à un agent de comptoir d'ajouter une voiture au parc. *(modifiée — R4)*
- **REQ-F-10** — Le système doit permettre à un agent de comptoir ou à un préparateur de mettre une voiture en entretien du… au… inclus. *(modifiée — R4, R7)*
- **REQ-F-11** — Le système doit permettre à un agent de comptoir ou à un préparateur de remettre une voiture en service. *(modifiée — R4, R7)*
- **REQ-F-12** — Le système doit permettre à un agent de comptoir de marquer une voiture « retirée ». *(modifiée — R4)*
- **REQ-F-13** — Le système doit permettre au responsable de fixer les tarifs journaliers. *
- **REQ-F-14** — Le système doit permettre au responsable d'accorder, avec un motif, une remise exceptionnelle. *(nouvelle — R7)*
- **REQ-F-15** — Le système doit permettre au responsable de suivre l'activité de l'agence. *
- **REQ-F-16** — Le système doit refuser une réservation pour laquelle aucune voiture de la catégorie n'est libre sur toute la période. *(modifiée — R2, R8)*

## Exigences non fonctionnelles

- **REQ-NF-01** — Le système doit être sécurisé. 
- **REQ-NF-02** — Le système doit être agréable à utiliser. 

## Règles métier

- **RM-01** — Seuls les particuliers peuvent louer. *(nouvelle — R1)*
- **RM-02** — Le client doit avoir 21 ans révolus au premier jour de la location. *(nouvelle — R1)*
- **RM-03** — Le client doit avoir son permis depuis plus de 2 ans au premier jour de la location (permis obtenu le 10 mars 2024 : location possible à partir du 11 mars 2026). *(nouvelle — R1)*
- **RM-04** — Une location dure de 1 à 30 jours comptés. *(nouvelle — R3)*
- **RM-05** — Tarif journalier : catégorie A 80 DT, B 120 DT, C 180 DT. *(nouvelle — R3)*
- **RM-06** — Une journée commencée est due : 24 h = 1 jour, 24 h et 1 minute = 2 jours. *(nouvelle — R9)*
- **RM-07** — Prix = nombre de jours comptés × tarif journalier de la catégorie. *(nouvelle — R9)*
- **RM-08** — À partir de 7 jours comptés, remise de 10 % sur le prix des jours, jamais sur les kilomètres. *(nouvelle — R3)*
- **RM-09** — Forfait week-end : une location prise un vendredi à partir de 17h00 et rendue au plus tard le lundi suivant à 9h00 ne compte jamais plus de 2 jours, dans toutes les catégories ; plus courte, elle compte ses jours normalement. *(nouvelle — R5)*
- **RM-10** — Retour avec plus de 2 heures de retard : le client perd la remise de 10 % sur toutes les réservations faites dans les 90 jours suivant ce retour (retour en retard le 1er mars : remise retrouvée pour une réservation faite à partir du 30 mai). *(nouvelle — R6)*
- **RM-11** — Remise exceptionnelle : accordée par le responsable seul, avec un motif, au plus 15 %, jamais ajoutée à la remise de 10 % ; si le client a droit aux deux, on applique la plus forte. *(nouvelle — R7)*
- **RM-12** — Il faut au moins 2 heures entre le retour prévu d'une location et le départ suivant de la même voiture (rendue à 10h00, elle peut repartir à 12h00, pas à 11h59). *(nouvelle — R8)*
- **RM-13** — Le prix annoncé à la réservation suppose le retour prévu ; au retour, toute journée commencée en plus à cause d'un retard est due. *(nouvelle — R9)*
- **RM-14** — Kilomètres inclus : 200 km par jour compté, cumulés sur toute la location ; au-delà, 0,300 DT par km, payé au retour. *(nouvelle — R9)*
- **RM-15** — Une réservation est confirmée immédiatement, sans validation. *(nouvelle — R2)*
- **RM-16** — Une voiture en entretien (du… au… inclus) ou retirée ne peut pas être attribuée. *(nouvelle — R4)*
- **RM-17** — Une voiture n'est jamais supprimée : une voiture vendue est marquée « retirée ». *(nouvelle — R4)*
- **RM-18** — Seul le responsable fixe les tarifs. *(nouvelle — R7)*
- **RM-19** — La caution est versée au retrait de la voiture. *(nouvelle — R2)*
## Hors périmètre v1

- Location par les entreprises — R1
- Choix d'une voiture précise par le client (il choisit une catégorie) — R2
- Suppression d'une voiture du parc — R4

## Questions ouvertes

- Le client peut-il annuler lui-même sa réservation ? Avec quel délai et quels frais ? (R4 ne parle que de l'annulation par l'agence.)
- Peut-on modifier une réservation, ou faut-il annuler et réserver à nouveau ? (R4 ne le dit pas.)
- Montant de la caution versée au retrait (R2).
- Forfait week-end : que se passe-t-il si la voiture est rendue après le lundi 9h00 ?
- Remise exceptionnelle : s'applique-t-elle seulement au prix des jours ? Se cumule-t-elle avec la perte de remise pour retard (RM-10) ?
- Retour avant la date prévue : le prix change-t-il ? Y a-t-il un remboursement ?
- Quels indicateurs le responsable veut-il suivre dans « suivre l'activité » ?
- Comment un nouveau client s'inscrit-il, et comment vérifie-t-on son âge et son permis (R10 ne parle que des clients habituels importés) ?
- La liste des voitures et des clients habituels sera importée depuis le tableur de l'agence (R10) : l'import fait-il partie de notre travail, ou est-il fait par l'agence ?