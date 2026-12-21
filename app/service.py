"""Couche Service : applique les règles métier (ADR-001)."""
import datetime

from app.erreurs import Conflit, RegleNonRespectee  # à garder avant regles_demande, qui l'importe d'ici
from app.modeles import HEURE_TUNIS, Reservation
from app import disponibilite, prix as regles_prix, regles_demande, remise


def heure_actuelle():
    return datetime.datetime.now(HEURE_TUNIS)


class ServiceReservation:
    def __init__(self, depot, maintenant=heure_actuelle):
        """maintenant : la fonction qui donne l'heure. Les tests la remplacent, car la
        remise dépend du jour où la demande est faite (RM-10)."""
        self.depot = depot
        self.maintenant = maintenant

    def reserver(self, demande):
        """US-02 — plan : docs/modeles/sequence-us-02.drawio.png"""
        # 1. Les règles de la demande (aucune lecture). Non respectées ? 400
        premier_jour = demande.dateDebut.date()
        regles_demande.verifier_particulier(demande.client.type)
        regles_demande.verifier_age(demande.client.dateNaissance, premier_jour)
        regles_demande.verifier_permis(demande.client.dateObtentionPermis, premier_jour)
        regles_demande.verifier_duree(demande.dateDebut, demande.dateFin)

        # 2. Lire les voitures, leurs réservations, leurs entretiens. Aucune libre ? 409
        voiture = self.chercher_voiture_libre(demande.categorie, demande.dateDebut, demande.dateFin)

        # 3. Lire les retours du client, puis calculer le prix.
        prix = self.calculer_prix(demande)

        # 4. Enregistrer la réservation, confirmée tout de suite (RM-15).
        return self.depot.enregistrer(Reservation(
            client=demande.client.nom, categorie=demande.categorie, voiture=voiture.immatriculation,
            dateDebut=demande.dateDebut, dateFinPrevue=demande.dateFin,
            statut="confirmée", prixAnnonce=prix))

    def chercher_voiture_libre(self, categorie, debut, fin):
        """La première voiture de la catégorie libre de debut à fin, sinon Conflit (409)."""
        motifs = set()   # pourquoi les voitures de la catégorie sont refusées
        for voiture in self.depot.lire_voitures(categorie):
            if disponibilite.est_retiree(voiture):
                motifs.add("RM-16")
                continue
            if disponibilite.est_en_entretien(self.depot.lire_entretiens(voiture.immatriculation), debut, fin):
                motifs.add("RM-16")
                continue
            reservations = self.depot.lire_reservations(voiture.immatriculation)
            if any(disponibilite.chevauche(debut, fin, r) for r in reservations):
                motifs.add("REQ-F-16")
                continue
            if any(disponibilite.trop_proche(debut, fin, r) for r in reservations):
                motifs.add("RM-12")
                continue
            return voiture
        # Aucune voiture libre. Si les voitures sont refusées pour des raisons différentes, on
        # annonce la plus générale : REQ-F-16, puis RM-12, puis RM-16.
        if "RM-12" in motifs and "REQ-F-16" not in motifs:
            raise Conflit("Il faut au moins 2 heures entre deux locations d'une même voiture : "
                          f"aucune voiture de catégorie {categorie} n'est disponible (RM-12).")
        if motifs == {"RM-16"}:
            raise Conflit(f"Aucune voiture de catégorie {categorie} n'est disponible : "
                          "voiture en entretien ou retirée (RM-16).")
        raise Conflit(f"Aucune voiture de catégorie {categorie} n'est disponible sur cette période (REQ-F-16).")

    def calculer_prix(self, demande):
        retours = self.depot.lire_retours(demande.client.nom)
        perdue = remise.remise_perdue(retours, self.maintenant().date())
        # RM-05 à RM-09 : le calcul est dans app/prix.py
        resultat = regles_prix.calculer_prix(demande.categorie, demande.dateDebut, demande.dateFin, perdue)
        return resultat["prixAnnonce"]
