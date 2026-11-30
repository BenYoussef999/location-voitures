# ADR-001 — Architecture en couches

## Contexte
Application de location de voitures (clients, agents de comptoir, préparateurs, responsable). Les règles métier (prix, âge minimum, pénalités de retard, durée de nettoyage) doivent être faciles à tester et à faire évoluer.

## Décision
Un monolithe en couches :
- **API** : reçoit les requêtes HTTP et renvoie les réponses (code, message).
- **Service** : applique les règles métier (RM, REQ).
- **Dépôt** : lit et enregistre les données.
- **Base de données** : stocke les voitures, catégories, clients et réservations.

Chaque couche n'appelle que la couche juste en dessous.

## Solutions écartées
- Microservices : trop complexe pour une agence de 12 voitures.
- Règles métier dans l'API : impossibles à tester sans HTTP.

## Conséquences
- Un client ne parle qu'à l'API ; seul le Service lit ou écrit dans le Dépôt.
- Les règles métier se testent sans HTTP.
- Les diagrammes de séquence doivent respecter ces couches.
