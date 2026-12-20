"""Couche API : reçoit les requêtes HTTP et renvoie les réponses (ADR-001).
Aucune règle métier ici : elles sont toutes dans le Service."""
import datetime

from fastapi import FastAPI
from fastapi.exceptions import RequestValidationError
from fastapi.openapi.utils import get_openapi
from fastapi.responses import JSONResponse

from app.depot import Depot
from app.erreurs import Conflit, RegleNonRespectee
from app.modeles import (Categorie, Client, DemandeReservation, Entretien, Erreur, Reservation,
                         Voiture)
from app.service import ServiceReservation, heure_actuelle


def reponse_refus(description):
    """Une réponse d'erreur du contrat : un objet Erreur, avec sa description."""
    return {"model": Erreur, "description": description}


def creer_app(depot, maintenant=heure_actuelle):
    service = ServiceReservation(depot, maintenant)
    app = FastAPI(title="Location de voitures", version="1.0.0")

    @app.exception_handler(RequestValidationError)
    def demande_mal_ecrite(requete, erreur):
        return JSONResponse(status_code=400, content={
            "message": "Demande mal écrite : vérifiez la catégorie (A, B ou C), les dates et le client."})

    @app.exception_handler(RegleNonRespectee)
    def regle_non_respectee(requete, refus):
        return JSONResponse(status_code=400, content={"message": str(refus)})

    @app.exception_handler(Conflit)
    def conflit(requete, refus):
        return JSONResponse(status_code=409, content={"message": str(refus)})

    @app.post("/reservations", summary="Réserver une catégorie de voiture (US-02)", status_code=201,
              response_model=Reservation,
              response_description="Réservation créée et confirmée immédiatement (RM-15)",
              responses={400: reponse_refus("Demande refusée par une règle (client non particulier, âge, "
                                            "permis, durée de 1 à 30 jours)"),
                         409: reponse_refus("Conflit avec l'état actuel du parc (aucune voiture libre, "
                                            "délai de 2 h non respecté, voiture en entretien)")})
    def reserver(demande: DemandeReservation):
        return service.reserver(demande)

    app.openapi = lambda: contrat(app)
    return app


def contrat(app):
    """Le contrat affiché sur /docs. FastAPI y ajoute une réponse 422 que notre
    contrat n'a pas (une demande mal écrite reçoit 400) : on la retire."""
    if app.openapi_schema is None:
        schema = get_openapi(title=app.title, version=app.version, routes=app.routes)
        for operations in schema["paths"].values():
            for operation in operations.values():
                operation["responses"].pop("422", None)
        for nom in ("HTTPValidationError", "ValidationError"):
            schema["components"]["schemas"].pop(nom, None)
        app.openapi_schema = schema
    return app.openapi_schema


def depot_de_demonstration():
    """La situation de départ des exemples de US-02. Elle revient à chaque redémarrage."""
    depot = Depot()
    for code, tarif in (("A", 80), ("B", 120), ("C", 180)):  # RM-05
        depot.ajouter_categorie(Categorie(code=code, tarifJournalier=tarif))
    for immatriculation in ("A1", "B1", "B2", "C1"):
        depot.ajouter_voiture(Voiture(immatriculation=immatriculation, categorie=immatriculation[0]))
    depot.ajouter_client(Client(nom="Sami", type="particulier",
                                dateNaissance=datetime.date(1991, 5, 12),
                                dateObtentionPermis=datetime.date(2015, 6, 20)))
    depot.enregistrer(Reservation(client="Autre client", categorie="A", voiture="A1",
                                  dateDebut=datetime.datetime(2026, 12, 7, 10),
                                  dateFinPrevue=datetime.datetime(2026, 12, 9, 10), prixAnnonce=160))
    depot.ajouter_entretien(Entretien(voiture="C1", debut=datetime.date(2026, 12, 14),
                                      fin=datetime.date(2026, 12, 16)))
    # Lignes 21 et 22 : Nadia a rendu sa voiture le 10 oct. 2026 avec 3 heures de retard
    depot.enregistrer(Reservation(client="Nadia", categorie="B", voiture="B1",
                                  dateDebut=datetime.datetime(2026, 10, 8, 10),
                                  dateFinPrevue=datetime.datetime(2026, 10, 10, 10), prixAnnonce=240,
                                  dateRetour=datetime.datetime(2026, 10, 10, 13)))
    return depot


# L'application lancée par : uvicorn app.main:app --reload
app = creer_app(depot_de_demonstration())
