# TP2 — Réponses aux questions Q3, Q7 et Q8

Projet : **Location de voitures**

## Q3. Analyse et correction des trois User Stories

### a) « En tant que développeur, je veux créer la table Réservation dans la base de données. »

**Pourquoi cette User Story pose problème :** Elle décrit une tâche technique de développement et non un besoin métier exprimé par un utilisateur.

**Correction :** En tant qu'agent de comptoir, je veux enregistrer une réservation pour un client présent à l'agence afin de lui garantir une voiture disponible pendant la période demandée.

### b) « En tant qu’enseignant, je veux gérer mes réservations. »

**Pourquoi cette User Story pose problème :** Le verbe « gérer » est trop vague et ne précise pas l'action attendue ni le résultat recherché.

**Correction :** En tant qu'agent de comptoir, je veux annuler une réservation à la demande d'un client afin de libérer la voiture pour une autre réservation.

Cette correction correspond à une opération explicitement confirmée par le responsable : l'agent de comptoir peut annuler une réservation. Les modalités précises d'annulation restent à clarifier.

### c) « En tant qu’utilisateur, je veux recevoir un e-mail de confirmation afin d’être informé. »

**Pourquoi cette User Story pose problème :** L'acteur « utilisateur » n'est pas précis et l'envoi d'un e-mail n'a pas été demandé ni confirmé par le responsable.

**Correction :** En tant que client, je veux voir la confirmation de ma réservation afin de savoir immédiatement que ma réservation est enregistrée.

Cette correction repose sur la réponse du responsable indiquant que la réservation est confirmée immédiatement. Aucun e-mail n'est ajouté car cette fonctionnalité n'a pas été demandée.

## Q7. Justification de la priorité de « Ajouter une voiture »

Dans notre projet, la User Story équivalente à « Ajouter une salle » est **US-09 — Ajouter une voiture au parc**. Elle reçoit la priorité **Should**.

L'ajout de voitures est important pour maintenir le parc à jour et permettre la prise en compte de nouveaux véhicules dans les réservations. Cependant, ce n'est pas indispensable au démarrage : le responsable a précisé que les voitures existantes (immatriculation et catégorie) seront importées depuis le tableur de l'agence. La fonctionnalité peut donc être réalisée après le parcours principal de réservation.

Le backlog actuel contient **7 User Stories Must sur 14**, soit exactement la moitié : la limite de « pas plus de la moitié » est respectée.

La consigne du TP demande également d'ajouter une User Story sur les réservations répétées avec la priorité **Won't**, car cette fonctionnalité est utile mais reportée à une version ultérieure. Cette User Story n'apparaît pas dans le backlog fourni avec le projet ; si elle y est ajoutée, sa priorité doit être **Won't**.

## Q8. User Stories qui ne sont pas prêtes

Selon la consigne, une User Story est prête seulement si elle possède :
- une priorité ;
- au moins deux critères d'acceptation ;
- aucune question ouverte qui empêche de commencer.

D'après le tableau « État de préparation — Q8 » du fichier `docs/backlog.md`, les User Stories suivantes ne sont pas prêtes :

| User Story | Ce qui manque ou doit être clarifié |
|---|---|
| **US-02 — Réserver une catégorie de voiture** | La méthode de vérification de l'âge et de l'ancienneté du permis ainsi que l'identification des nouveaux clients doivent être précisées. |
| **US-03 — Voir le prix d'une location** | Le traitement de la remise exceptionnelle sur les kilomètres et le prix en cas de retour anticipé restent à clarifier. |
| **US-04 — Réserver au comptoir** | La vérification des justificatifs et l'identification d'un nouveau client restent à préciser. |
| **US-05 — Enregistrer le retrait** | Le montant de la caution et les informations à enregistrer à son sujet ne sont pas définis. |
| **US-06 — Enregistrer le retour** | Le traitement d'un retour anticipé et d'un kilométrage inférieur à celui du retrait doit être précisé. |
| **US-07 — Annuler une réservation** | Les éventuels frais, le délai limite d'annulation et les règles de remboursement ne sont pas définis. |
| **US-08 — Calculer le prix final** | Le traitement du prix en cas de retour anticipé doit être clarifié. |
| **US-09 — Ajouter une voiture** | Les informations obligatoires à enregistrer et les rôles autorisés à ajouter une voiture doivent être confirmés. |
| **US-10 — Gérer l'entretien** | Le motif d'entretien et la possibilité d'une remise en service avant la date prévue restent à préciser. |
| **US-11 — Retirer une voiture** | Le droit du responsable à effectuer également le retrait d'une voiture du parc doit être confirmé. |
| **US-12 — Fixer les tarifs** | Il faut préciser si un nouveau tarif s'applique uniquement aux nouvelles réservations ou aussi aux réservations déjà confirmées. |
| **US-13 — Accorder une remise exceptionnelle** | Il faut préciser si cette remise porte uniquement sur le prix des jours ou également sur les kilomètres supplémentaires. |
| **US-14 — Suivre l'activité** | Les indicateurs à afficher et les périodes de suivi ne sont pas définis. De plus, cette User Story ne possède pas encore deux critères d'acceptation. |

**US-01 — Voir les catégories de voitures disponibles** est la seule User Story considérée comme prête dans le tableau actuel du backlog. Elle possède une priorité, au moins deux critères d'acceptation et aucune question bloquante identifiée.

