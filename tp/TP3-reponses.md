# TP3 — Réponses

## Partie 1 — Diagramme de cas d'utilisation

### Q1 — Les acteurs

**a) Qui utilise le système ?**

| Acteur | Story du backlog qui le montre |
|---|---|
| Client | US-02 : « Réserver une catégorie de voiture » (aussi US-01 et US-03) |
| Agent de comptoir | US-05 : « Enregistrer le retrait d'une voiture » (aussi US-04, US-06, US-07, US-08, US-09, US-11) |
| Préparateur | US-10 : « Mettre une voiture en entretien et la remettre en service » |
| Responsable | US-12 : « Fixer les tarifs journaliers » (aussi US-13 et US-14) |

**b) Pourquoi ces trois candidats ne sont pas des acteurs ?**

- **Le client présent au comptoir** : quand l'agent réserve pour lui (US-04), c'est l'agent qui utilise le système, pas le client. Le client n'est acteur que lorsqu'il utilise lui-même la plateforme en ligne.
- **Le tableur de l'agence** : il sert uniquement à importer les voitures et les clients au démarrage, en dehors de l'application, et aucune story ne lui donne un objectif.
- **La base de données** : elle fait partie du système (elle est dans le cadre, pas à l'extérieur) et elle n'a aucun objectif propre.

### Q2 — Les cas d'utilisation

**a) Cas d'utilisation par acteur (verbe + objet)**

| Acteur | Cas d'utilisation |
|---|---|
| Client | Voir les catégories disponibles · Réserver une catégorie · Voir le prix d'une location |
| Agent de comptoir | Réserver pour un client au comptoir · Enregistrer le retrait · Enregistrer le retour · Annuler une réservation · Calculer le prix final · Ajouter une voiture au parc · Marquer une voiture comme retirée |
| Préparateur | Mettre une voiture en entretien / remettre en service |
| Responsable | Fixer les tarifs journaliers · Accorder une remise exceptionnelle · Suivre l'activité de l'agence |

**Quelle story ne devient pas un cas d'utilisation ?** Aucune : le backlog ne contient aucune story Won't, donc les 14 stories deviennent des cas d'utilisation. Une story Won't resterait en dehors du diagramme.

**b) Lequel est un cas d'utilisation ?**

- « **Annuler une réservation** » est un cas d'utilisation : c'est un objectif de l'agent de comptoir (libérer la voiture).
- « Saisir la date dans le formulaire » n'en est pas un : c'est une étape d'écran à l'intérieur de « Réserver une catégorie ».
- « Vérifier le chevauchement » n'en est pas un : c'est le système qui le fait, pas l'acteur. C'est une règle à l'intérieur de « Réserver une catégorie ».

Test : l'acteur peut-il dire « aujourd'hui, j'ai utilisé le système pour… » ? « … annuler une réservation » : oui. « … saisir une date » ou « … vérifier un chevauchement » : non.

## Partie 2 — Modèle du domaine

### Q4 — Les classes et leurs attributs

**a) D'où viennent les attributs de Voiture et de Catégorie** (équivalent de Salle)

| Classe | Attribut | Source |
|---|---|---|
| Voiture | immatriculation | R10 : les voitures sont importées avec leur immatriculation et leur catégorie ; REQ-F-09 |
| Voiture | statut (en service ou retirée) | R4 / REQ-F-12 et RM-17 : une voiture vendue est « retirée », jamais supprimée |
| Catégorie | code (A, B ou C) | R3 / RM-05 : trois catégories ; R2 : le client choisit une catégorie |
| Catégorie | tarifJournalier | R3 / RM-05 (80, 120, 180 DT) ; REQ-F-13 et RM-18 : seul le responsable le fixe |

**b) Réservation**

| Attribut | Règle qui le justifie |
|---|---|
| dateDebut, dateFinPrevue | REQ-F-01, REQ-F-02, REQ-F-16 (période demandée) ; RM-04 (1 à 30 jours) ; RM-06 (journée commencée) ; RM-09 (forfait week-end) ; RM-12 (retour prévu) |
| statut (confirmée ou annulée) | RM-15 (confirmée immédiatement) ; REQ-F-07 (annulation) |
| prixAnnonce | REQ-F-03 ; RM-05 à RM-09 |
| dateRetrait, kmRetrait | REQ-F-05 (retrait : date, heure, kilométrage) |
| dateRetour, kmRetour | REQ-F-06 (retour) ; RM-10 (retard de plus de 2 h) ; RM-13 (retard) ; RM-14 (kilomètres) |
| prixFinal | REQ-F-08 ; RM-13 ; RM-14 |
| remiseExceptionnelle, motifRemise | REQ-F-14 ; RM-11 (au plus 15 %, avec un motif) |

**Enseignant → Client**

| Attribut | Règle qui le justifie |
|---|---|
| nom | R10 (clients habituels importés), REQ-F-04 (réserver pour un client présent) : il faut identifier le client. Hypothèse, pas une règle écrite. |
| dateNaissance | RM-02 (21 ans révolus au premier jour) |
| dateObtentionPermis | RM-03 (permis depuis plus de 2 ans) |
| type (particulier ou société) | RM-01 (seuls les particuliers louent) ; hypothèse de US-02, ligne 16 |

**Entretien** (4e classe, voir le choix plus bas)

| Attribut | Règle qui le justifie |
|---|---|
| debut, fin (incluse) | REQ-F-10 (« du… au… inclus ») ; RM-16 |

**Non modélisé :**
- **La date du dernier retour en retard** (RM-10) : elle se calcule à partir des réservations du client (dateRetour comparée à dateFinPrevue + 2 h), donc ce n'est pas un attribut.
- **Le montant de la caution** (RM-19) : c'est une question ouverte.

### Q5 — Les associations

**a)** Un client fait **0..*** réservation(s). Une réservation est faite par **1** client. Une voiture a **0..*** réservation(s). Une réservation concerne **1** voiture. Une catégorie regroupe **0..*** voiture(s). Une voiture appartient à **1** catégorie. Une voiture a **0..*** entretien(s). Un entretien concerne **1** voiture.

Pourquoi Réservation est une classe à part : elle relie un client et une voiture, et elle porte ses propres informations (dates, kilométrages, prix, remise). Une voiture est louée plusieurs fois au fil du temps, et un client réserve plusieurs fois. Un simple attribut de Voiture ne pourrait ni garder plusieurs réservations, ni dire quel client les a faites.  


## Partie 3 — Contrat d'API

### Q6 — Lire l'exemple (GET /salles/libres, équivalent de GET /categories/libres)

**a)** Les données envoyées sont dans `parameters` (`dateDebut`, `dateFin`), avec `in: query` : elles sont dans l'adresse. Les réponses possibles sont dans `responses`, une par code (`"200"`, `"400"`).

**b)** Un code **400** avec un objet `Erreur` qui contient un `message`, par exemple « La date de fin doit être après la date de début. »

**c)** `$ref: "#/components/schemas/Categorie"` renvoie au schéma `Categorie`, défini une seule fois dans `components/schemas`. On ne le recopie pas : si Categorie change, on le modifie à un seul endroit.

### Q7 c — 409 aujourd'hui et 201 demain ? 400 aujourd'hui et 201 demain ?

**409 aujourd'hui, 201 demain : oui.** Ligne 1 de US-02 (catégorie A, du lun. 7 déc. 10h00 au mer. 9 déc. 10h00) : si l'agence annule la réservation de A1, la même demande est acceptée. De même pour la ligne 8 : si C1 est remise en service avant le 15 déc., la demande passe.

**400 aujourd'hui, 201 demain : non.** Ligne 12 (31 jours) ou ligne 16 (société) : la demande enfreint une règle (RM-04, RM-01), quel que soit l'état du parc. Il faut changer la demande.

C'est toute la différence : avec 400, le client doit corriger sa demande ; avec 409, sa demande est bonne, mais le parc ne convient pas pour le moment.