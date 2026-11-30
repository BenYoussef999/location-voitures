# US-02 — Réserver une catégorie de voiture

En tant que client, je veux réserver une catégorie de voiture sur une période donnée
afin de disposer d'une voiture pour mon déplacement.

**Exigences liées :** REQ-F-02, REQ-F-03, REQ-F-16, RM-01, RM-02, RM-03, RM-04, RM-05, RM-06, RM-07, RM-08, RM-09, RM-10, RM-12, RM-15, RM-16

## Exemples

Situation de départ. Chaque demande est évaluée seule, sur cette situation :

- Catégorie A : une seule voiture, A1, réservée du lundi 7 déc. 2026 10h00 au mercredi 9 déc. 2026 10h00 (retour prévu).
- Catégorie B : deux voitures, B1 et B2, libres.
- Catégorie C : une seule voiture, C1, en entretien du 14 au 16 déc. 2026 inclus.
- Sauf mention contraire, la demande est faite aujourd'hui (samedi 28 nov. 2026) par Sami : particulier, 35 ans, permis depuis 2015, jamais rendu une voiture en retard.
- Le prix indiqué est le prix des jours (les kilomètres se paient au retour).

| #  | Demande                                                                                      | Décision             | Règle                                                    | Code HTTP |
|----|----------------------------------------------------------------------------------------------|----------------------|----------------------------------------------------------|------------|
| 1  | A, lun. 7 déc. 10h00 → mer. 9 déc. 10h00                                                     | Refusée              | REQ-F-16 : A1 déjà réservée sur ce créneau               | **409** |
| 2  | A, mar. 8 déc. 08h00 → jeu. 10 déc. 08h00                                                    | Refusée              | REQ-F-16 : chevauchement partiel                         | **409** |
| 3  | A, dim. 6 déc. 10h00 → jeu. 10 déc. 10h00                                                    | Refusée              | REQ-F-16 : la demande englobe la réservation existante   | **409** |
| 4  | A, mer. 9 déc. 12h00 → ven. 11 déc. 12h00                                                    | Acceptée — 160 DT    | RM-12 : exactement 2 h après le retour prévu             | **201** |
| 5  | A, mer. 9 déc. 11h00 → ven. 11 déc. 11h00                                                    | Refusée              | RM-12 : moins de 2 h après le retour prévu               | **409** |
| 6  | B, lun. 7 déc. 10h00 → mer. 9 déc. 10h00 (2 jours)                                           | Acceptée — 240 DT    | RM-05, RM-07, RM-15 : confirmée immédiatement            | **201** |
| 7  | B, lun. 7 déc. 10h00 → mar. 8 déc. 10h01                                                     | Acceptée — 240 DT    | RM-06 : 24 h 01 = 2 jours                                | **201** |
| 8  | C, mar. 15 déc. 10h00 → jeu. 17 déc. 10h00                                                   | Refusée              | RM-16 : C1 en entretien                                  | **409** |
| 9  | B, lun. 14 déc. 09h00 → lun. 21 déc. 09h00 (7 jours)                                         | Acceptée — 756 DT    | RM-08 : 840 DT − 10 %                                    | **201** |
| 10 | B, lun. 14 déc. 09h00 → dim. 20 déc. 09h00 (6 jours)                                         | Acceptée — 720 DT    | RM-08 : pas de remise sous 7 jours                       | **201** |
| 11 | B, lun. 14 déc. 09h00 → mer. 13 janv. 2027 09h00 (30 jours)                                  | Acceptée — 3 240 DT  | RM-04 : limite des 30 jours ; RM-08 : 3 600 DT − 10 %    | **201** |
| 12 | B, lun. 14 déc. 09h00 → jeu. 14 janv. 2027 09h00 (31 jours)                                  | Refusée              | RM-04 : plus de 30 jours                                 | **400** |
| 13 | B, ven. 4 déc. 17h00 → lun. 7 déc. 09h00                                                     | Acceptée — 240 DT    | RM-09 : forfait week-end, plafonné à 2 jours             | **201** |
| 14 | B, ven. 4 déc. 16h59 → lun. 7 déc. 09h00                                                     | Acceptée — 360 DT    | RM-09 non applicable (prise avant 17h00) : 3 jours       | **201** |
| 15 | B, ven. 4 déc. 17h00 → lun. 7 déc. 09h01                                                     | À confirmer          | RM-09 : question ouverte (retour après lundi 9h00)       | **201 si l'hypothèse est retenue** |
| 16 | B, lun. 14 déc. 09h00 → jeu. 17 déc. 09h00, client = une société                            | Refusée              | RM-01 : seuls les particuliers louent                    | **400** |
| 17 | B, lun. 14 déc. 09h00 → jeu. 17 déc. 09h00, client né le 15 déc. 2005, permis obtenu le 20 déc. 2023 | Refusée     | RM-02 : 20 ans le 14 déc. 2026                           | **400** |
| 18 | B, lun. 14 déc. 09h00 → jeu. 17 déc. 09h00, client né le 14 déc. 2005, permis obtenu le 20 déc. 2023 | Acceptée — 360 DT | RM-02 : 21 ans révolus le jour même                | **201** |
| 19 | B, lun. 14 déc. 09h00 → jeu. 17 déc. 09h00, permis obtenu le 14 déc. 2024                    | Refusée              | RM-03 : exactement 2 ans, pas « plus de 2 ans »          | **400** |
| 20 | B, lun. 14 déc. 09h00 → jeu. 17 déc. 09h00, permis obtenu le 13 déc. 2024                    | Acceptée — 360 DT    | RM-03 : plus de 2 ans                                    | **201** |
| 21 | B, lun. 11 janv. 2027 09h00 → lun. 18 janv. 2027 09h00 (7 jours), demande faite le jeu. 7 janv. 2027, client rendu en retard (3 h) le 10 oct. 2026 | Acceptée — 840 DT | RM-10 : remise de 10 % perdue (moins de 90 jours) | **201** |
| 22 | Même location que la ligne 21, demande faite le ven. 8 janv. 2027                            | Acceptée — 756 DT    | RM-10 : 90 jours écoulés, remise retrouvée               | **201** |

Code HTTP (TP3) : **201** = réservation créée ; **400** = la demande elle-même enfreint une règle, elle sera toujours refusée (RM-01 à RM-04) ; **409** = la demande est correcte mais entre en conflit avec l'état actuel du parc (REQ-F-16, RM-12, RM-16) : elle peut réussir plus tard si l'état change.

## Critères d'acceptation

- [ ] Étant donné que B1 et B2 sont libres du lundi 7 déc. 2026 10h00 au mercredi 9 déc. 2026 10h00, quand je réserve la catégorie B pour cette période, alors la réservation est confirmée immédiatement et le prix annoncé est 240 DT.
- [ ] Étant donné que A1 est réservée du lundi 7 déc. 2026 10h00 au mercredi 9 déc. 2026 10h00, quand je demande la catégorie A du mardi 8 déc. 08h00 au jeudi 10 déc. 08h00, alors la réservation est refusée et un message indique qu'aucune voiture de cette catégorie n'est disponible sur cette période.
- [ ] Étant donné que A1 doit être rendue le mercredi 9 déc. 2026 à 10h00, quand je demande la catégorie A du mercredi 9 déc. 2026 11h00 au vendredi 11 déc. 2026 11h00, alors la réservation est refusée et un message indique qu'il faut au moins 2 heures entre deux locations d'une même voiture.
- [ ] Étant donné que C1 est en entretien du 14 au 16 déc. 2026 inclus, quand je demande la catégorie C du mardi 15 déc. 10h00 au jeudi 17 déc. 10h00, alors la réservation est refusée et un message indique qu'aucune voiture de cette catégorie n'est disponible.
- [ ] Étant donné que la catégorie B est libre, que je suis né le 15 déc. 2005 et que j'ai obtenu mon permis le 20 déc. 2023, quand je demande la catégorie B du lundi 14 déc. 2026 09h00 au jeudi 17 déc. 2026 09h00, alors la réservation est refusée et un message indique qu'il faut avoir 21 ans révolus au premier jour de la location.
- [ ] Étant donné que la catégorie B est libre, quand je demande la catégorie B du lundi 14 déc. 2026 09h00 au jeudi 14 janv. 2027 09h00 (31 jours), alors la réservation est refusée et un message indique qu'une location dure au maximum 30 jours.
- [ ] Étant donné que la catégorie B est libre, quand je réserve la catégorie B du lundi 14 déc. 2026 09h00 au lundi 21 déc. 2026 09h00 (7 jours), alors le prix annoncé est 756 DT.
- [ ] Étant donné que la catégorie B est libre, quand je réserve la catégorie B du vendredi 4 déc. 2026 17h00 au lundi 7 déc. 2026 09h00, alors le prix annoncé est 240 DT.

## Questions ouvertes

- Ligne 15 : une location prise le vendredi à 17h00 et rendue le lundi à 09h01 bénéficie-t-elle du forfait week-end ? Le client ne dit que « rendue au plus tard le lundi à 9h00 ». Hypothèse en attendant sa réponse : non, le prix est calculé normalement (3 jours, 360 DT).
- Lignes 17 à 20 : comment le système connaît-il l'âge du client et la date de son permis (saisie par le client, vérification des justificatifs au retrait) ? Le client n'en parle pas. Hypothèse : le client saisit sa date de naissance et la date d'obtention de son permis.
- Ligne 16 : comment le système sait-il qu'un client est une société ? Hypothèse : le compte du client indique s'il est un particulier ou une société.

