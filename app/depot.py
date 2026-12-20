"""Couche Dépôt : lit et enregistre les données dans la base (ADR-001).
Aucune règle métier ici : le Dépôt donne les données, le Service décide."""
import sqlite3

from app.modeles import Categorie, Client, Entretien, Reservation, Voiture


class Depot:
    def __init__(self, fichier=":memory:"):
        self.base = sqlite3.connect(fichier, check_same_thread=False)
        self.base.row_factory = sqlite3.Row
        self.base.executescript("""
            CREATE TABLE IF NOT EXISTS categorie (
                code TEXT PRIMARY KEY, tarifJournalier REAL);
            CREATE TABLE IF NOT EXISTS voiture (
                immatriculation TEXT PRIMARY KEY, categorie TEXT REFERENCES categorie(code), statut TEXT);
            CREATE TABLE IF NOT EXISTS entretien (
                id INTEGER PRIMARY KEY, voiture TEXT REFERENCES voiture(immatriculation),
                debut TEXT, fin TEXT);
            CREATE TABLE IF NOT EXISTS client (
                nom TEXT PRIMARY KEY, type TEXT, dateNaissance TEXT, dateObtentionPermis TEXT);
            CREATE TABLE IF NOT EXISTS reservation (
                id INTEGER PRIMARY KEY, client TEXT, categorie TEXT,
                voiture TEXT REFERENCES voiture(immatriculation),
                dateDebut TEXT, dateFinPrevue TEXT, statut TEXT, prixAnnonce REAL, dateRetour TEXT);
        """)

    # --- Le parc et les clients (importés depuis le tableur de l'agence, R10) ---

    def ajouter_categorie(self, categorie):
        self._ecrire("INSERT INTO categorie VALUES (?, ?)", (categorie.code, categorie.tarifJournalier))

    def lire_categorie(self, code):
        """La catégorie qui porte ce code, ou None si elle n'existe pas."""
        lignes = self._lire(Categorie, "SELECT * FROM categorie WHERE code = ?", (code,))
        return lignes[0] if lignes else None

    def ajouter_voiture(self, voiture):
        self._ecrire("INSERT INTO voiture VALUES (?, ?, ?)",
                     (voiture.immatriculation, voiture.categorie, voiture.statut))

    def lire_voitures(self, code_categorie):
        """Toutes les voitures d'une catégorie, même « retirées » : le Service les écarte (RM-16)."""
        return self._lire(Voiture, "SELECT * FROM voiture WHERE categorie = ? ORDER BY immatriculation",
                          (code_categorie,))

    def ajouter_entretien(self, entretien):
        self._ecrire("INSERT INTO entretien (voiture, debut, fin) VALUES (?, ?, ?)",
                     (entretien.voiture, entretien.debut.isoformat(), entretien.fin.isoformat()))

    def lire_entretiens(self, immatriculation):
        return self._lire(Entretien, "SELECT * FROM entretien WHERE voiture = ? ORDER BY debut",
                          (immatriculation,))

    def ajouter_client(self, client):
        self._ecrire("INSERT INTO client VALUES (?, ?, ?, ?)",
                     (client.nom, client.type, client.dateNaissance.isoformat(),
                      client.dateObtentionPermis.isoformat()))

    def lire_client(self, nom):
        """Le client qui porte ce nom, ou None s'il n'existe pas."""
        lignes = self._lire(Client, "SELECT * FROM client WHERE nom = ?", (nom,))
        return lignes[0] if lignes else None

    # --- Les réservations ---

    def lire_reservations(self, immatriculation):
        """Les réservations confirmées d'une voiture, de la plus ancienne à la plus récente."""
        return self._lire(
            Reservation,
            "SELECT * FROM reservation WHERE voiture = ? AND statut = 'confirmée' ORDER BY dateDebut",
            (immatriculation,))

    def lire_retours(self, nom_client):
        """Les réservations de ce client dont la voiture a été rendue. Le Service compare
        dateRetour à dateFinPrevue pour savoir si le retour était en retard (RM-10)."""
        return self._lire(
            Reservation,
            "SELECT * FROM reservation WHERE client = ? AND dateRetour IS NOT NULL ORDER BY dateRetour",
            (nom_client,))

    def enregistrer(self, reservation):
        retour = reservation.dateRetour
        self._ecrire(
            "INSERT INTO reservation (client, categorie, voiture, dateDebut, dateFinPrevue, statut,"
            " prixAnnonce, dateRetour) VALUES (?, ?, ?, ?, ?, ?, ?, ?)",
            (reservation.client, reservation.categorie, reservation.voiture,
             reservation.dateDebut.isoformat(), reservation.dateFinPrevue.isoformat(),
             reservation.statut, reservation.prixAnnonce, retour.isoformat() if retour else None))
        return reservation

    # --- Outils internes ---

    def _ecrire(self, requete, valeurs):
        self.base.execute(requete, valeurs)
        self.base.commit()

    def _lire(self, classe, requete, valeurs):
        return [classe(**dict(ligne)) for ligne in self.base.execute(requete, valeurs).fetchall()]
