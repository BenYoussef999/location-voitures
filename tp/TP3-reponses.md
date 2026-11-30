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
### Q8 — Lire l'exemple (GET /categories/libres, US-01)

**a)** Les lignes de vie sont **Client**, **API**, **Service** et **Dépôt**. Le client ne parle jamais au Dépôt, à cause de l'architecture en couches (ADR-001) : il ne s'adresse qu'à l'API, qui passe la demande au Service ; seul le Service lit le Dépôt.

**b)** Une **flèche pleine** est un message, c'est-à-dire une demande (`GET /categories/libres`, l'appel au Service, « lire les voitures et les réservations »). Une flèche en **pointillés** est une réponse (« données », « catégories libres », « 200 + liste », « 400 + message »).

**c)** Non. Le cadre `break [dates invalides]` renvoie 400 puis arrête le scénario : la lecture du Dépôt, placée sous le cadre, n'est jamais atteinte.

*Remarque : le diagramme d'exemple de US-01 n'est pas dans le dossier ; les réponses ci-dessus décrivent sa structure d'après l'architecture (ADR-001) et le contrat `GET /categories/libres`.*

### Q9 — Préparer le diagramme de US-02

**a) Qui envoie, qui reçoit**

| Étape | Qui envoie | Qui reçoit | Message |
|---|---|---|---|
| 1 | Client | API | `POST /reservations` (categorie, dateDebut, dateFin, client) |
| 2 | API | Service | `reserver(demande)` |
| 3 | Service | Service | vérifier les règles de la demande : particulier (RM-01), 21 ans (RM-02), permis (RM-03), durée de 1 à 30 jours (RM-04) |
| 4 | Service | Dépôt | lire les voitures de la catégorie |
| 5 | Service | Dépôt | lire leurs réservations et leurs entretiens |
| 6 | Service | Service | chercher une voiture libre : pas de chevauchement (REQ-F-16), 2 h d'écart (RM-12), ni entretien ni retirée (RM-16) |
| 7 | Service | Dépôt | lire les retours en retard du client (RM-10) |
| 8 | Service | Service | calculer le prix (RM-05 à RM-09, remise selon RM-10) |
| 9 | Service | Dépôt | enregistrer la réservation (confirmée immédiatement, RM-15) |
| 10 | Service | API | réservation créée (réponse) |
| 11 | API | Client | 201 + réservation (réponse) |

Points clés : les étapes 3, 6 et 8 sont faites par le Service lui-même. Les étapes 4, 5, 7 et 9 vont toujours du Service au Dépôt, jamais de l'API au Dépôt.

**b) Les deux arrêts**

| Arrêt | Après l'étape | Réponse | Lignes du tableau de US-02 |
|---|---|---|---|
| Une règle de la demande n'est pas respectée (société, âge, permis, durée) | 3 | 400 + message | 12, 16, 17, 19 |
| Aucune voiture de la catégorie n'est libre (réservée, moins de 2 h d'écart, en entretien) | 6 | 409 + message | 1, 2, 3, 5, 8 |

Les lignes 4, 6, 7, 9, 10, 11, 13, 14, 18, 20, 21 et 22 ne s'arrêtent nulle part : elles vont jusqu'au **201**. La ligne 15 dépend de la question ouverte sur le forfait week-end : avec l'hypothèse retenue, elle aboutit aussi à 201.

Ordre des vérifications : d'abord ce qui ne demande **aucune lecture** (règles de la demande, étape 3), puis les voitures et leurs réservations (étapes 4 à 6). On évite ainsi des lectures inutiles pour une demande déjà fausse. Le prix (étapes 7 et 8) n'est calculé qu'une fois la voiture trouvée, car un refus n'a pas besoin de prix.

### Q10 — Le diagramme

![Diagramme de séquence de US-02](../docs/modeles/sequence-us-02.drawio.png)

4 lignes de vie (Client, API, Service, Dépôt) ; messages en flèches pleines, réponses en pointillés ; un cadre `break` juste après chaque vérification, dans l'ordre ; une seule réponse 201, tout en bas ; aucune flèche ne saute une couche.

### Q11 — Pourquoi le Service, et pas l'API ?

Le chevauchement (REQ-F-16) et les autres règles de US-02 (RM-01 à RM-16) sont des règles métier, et l'ADR-001 place les règles métier dans le Service. L'API se contente de recevoir la requête et de traduire le résultat en code HTTP (400 ou 409 pour un refus, 201 pour une réservation créée).

Autres raisons valables :
- Le Service a besoin du Dépôt pour lire les voitures et les réservations, et seul le Service l'appelle.
- Les règles se testent sans HTTP (TP4).
- Les règles restent au même endroit si on ajoute un autre point d'entrée : la réservation au comptoir (US-04) applique « les mêmes règles qu'en ligne » (REQ-F-04), donc le même Service.
