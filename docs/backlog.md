# Product Backlog — Location de voitures

Les priorités sont attribuées selon la méthode MoSCoW. Le nombre de User Stories classées Must ne dépasse pas la moitié du backlog : 7 Must sur 14 User Stories.

| ID | User Story | Acteur principal | Priorité |
|---|---|---|---|
| US-01 | Voir les catégories de voitures disponibles | Client | Must |
| US-02 | Réserver une catégorie de voiture | Client | Must |
| US-03 | Voir le prix d'une location | Client | Must |
| US-04 | Réserver une voiture pour un client au comptoir | Agent de comptoir | Must |
| US-05 | Enregistrer le retrait d'une voiture | Agent de comptoir | Must |
| US-06 | Enregistrer le retour d'une voiture | Agent de comptoir | Must |
| US-07 | Annuler une réservation | Agent de comptoir | Could |
| US-08 | Calculer le prix final d'une location | Agent de comptoir | Must |
| US-09 | Ajouter une voiture au parc | Agent de comptoir | Should |
| US-10 | Mettre une voiture en entretien et la remettre en service | Préparateur | Should |
| US-11 | Marquer une voiture comme retirée | Agent de comptoir | Could |
| US-12 | Fixer les tarifs journaliers | Responsable | Should |
| US-13 | Accorder une remise exceptionnelle | Responsable | Could |
| US-14 | Suivre l'activité de l'agence | Responsable | Could |

## Justification des priorités — Q7

Les User Stories US-01, US-02 et US-03 sont Must car elles couvrent le parcours essentiel du client : consulter les catégories disponibles, réserver une catégorie et connaître le prix exact avant de confirmer. Le responsable de l'agence a confirmé que la réservation en ligne d'une voiture réellement disponible au prix exact selon les règles est essentielle.

US-04, US-05, US-06 et US-08 sont également Must car elles permettent à l'agence d'assurer le service au comptoir : effectuer une réservation pour un client présent, enregistrer le retrait et le retour, puis calculer le prix final selon les journées et les kilomètres réellement dus.

US-09 et US-10 sont Should : la gestion du parc et des périodes d'entretien est importante pour maintenir des disponibilités correctes, mais les voitures et les clients habituels sont initialement importés depuis le tableur de l'agence. Ces fonctionnalités restent nécessaires pour la gestion courante du parc.

US-12 est Should : le responsable doit pouvoir gérer les tarifs, mais les tarifs initiaux des catégories sont déjà définis. La modification des tarifs est donc importante sans être indispensable au premier parcours de réservation.

US-07, US-11, US-13 et US-14 sont Could. L'annulation par l'agence, le retrait d'une voiture vendue, les remises exceptionnelles et le tableau de suivi apportent des fonctions utiles, mais elles ne sont pas prioritaires par rapport au parcours principal de réservation et de location.

La règle de l'exercice est respectée : 7 User Stories sur 14 sont classées Must, soit exactement la moitié du backlog.

## État de préparation — Q8

Une User Story est considérée comme prête si elle possède une priorité, au moins deux critères d'acceptation et aucune question ouverte bloquante. Le nombre indiqué ci-dessous correspond au nombre réel de critères présents dans chaque fichier de User Story.

| ID | Priorité | Critères d'acceptation | Question bloquante ? | Prête ? | Justification |
|---|---|---:|---|---|---|
| US-01 | Must | 3 | Non | Oui | Trois critères vérifiables couvrent l'affichage des catégories disponibles et l'exclusion des voitures indisponibles. |
| US-02 | Must | 8 | Oui | Non | La vérification de l'âge et du permis ainsi que l'identification des nouveaux clients restent à préciser. |
| US-03 | Must | 4 | Oui | Non | Le traitement de la remise exceptionnelle sur les kilomètres et du retour anticipé reste à préciser. |
| US-04 | Must | 4 | Oui | Non | La vérification des justificatifs et l'identification d'un nouveau client restent à préciser. |
| US-05 | Must | 3 | Oui | Non | Le montant de la caution et les informations à enregistrer ne sont pas définis. |
| US-06 | Must | 3 | Oui | Non | Le traitement d'un retour anticipé et d'un kilométrage inférieur à celui du retrait reste à préciser. |
| US-07 | Could | 3 | Oui | Non | Les frais, le délai d'annulation et le remboursement ne sont pas définis. |
| US-08 | Must | 4 | Oui | Non | Le traitement du retour anticipé reste à préciser. |
| US-09 | Should | 3 | Oui | Non | Les informations obligatoires d'une voiture et les droits d'ajout restent à confirmer. |
| US-10 | Should | 3 | Oui | Non | Le motif d'entretien et la possibilité d'une remise en service anticipée restent à préciser. |
| US-11 | Could | 3 | Oui | Non | Le droit du responsable à retirer une voiture du parc reste à confirmer. |
| US-12 | Should | 3 | Oui | Non | L'application d'un nouveau tarif aux réservations déjà confirmées reste à préciser. |
| US-13 | Could | 4 | Oui | Non | L'application de la remise exceptionnelle aux kilomètres reste à préciser. |
| US-14 | Could | 0 | Oui | Non | Les indicateurs et les périodes de suivi ne sont pas définis ; aucun critère n'est inventé. |

### Remarque

Les réponses du responsable ont clarifié les conditions d'âge et de permis, le forfait week-end (prise en charge le vendredi à partir de 17h00 et retour au plus tard le lundi à 09h00), la non-cumulabilité des remises et l'application de la remise la plus élevée, ainsi que le délai minimal de 2 heures entre deux locations d'une même voiture.

Les questions encore ouvertes dans le tableau concernent les points qui ne sont pas suffisamment précisés dans les réponses disponibles. Elles ne doivent pas être considérées comme des règles décidées. En particulier, les critères de US-14 restent à définir avec le responsable.
