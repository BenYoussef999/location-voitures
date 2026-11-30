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