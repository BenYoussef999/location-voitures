"""Les données de départ de chaque test. pytest les recrée avant chaque test."""
import datetime

import pytest
from fastapi.testclient import TestClient

from app.main import creer_app, depot_de_demonstration
from app.modeles import HEURE_TUNIS
from app.service import ServiceReservation


class Horloge:
    """L'heure vue par le Service. Sauf mention contraire, la demande est faite
    le samedi 28 novembre 2026 ; un test peut changer ce jour."""
    jour = datetime.date(2026, 11, 28)

    def __call__(self):
        return datetime.datetime.combine(self.jour, datetime.time(12), HEURE_TUNIS)


@pytest.fixture
def horloge():
    return Horloge()


@pytest.fixture
def depot():
    """Étant donné : A1 réservée du lun. 7 déc. 10h00 au mer. 9 déc. 10h00 · B1 et B2 libres ·
    C1 en entretien du 14 au 16 déc. · Nadia a rendu une voiture en retard le 10 oct."""
    return depot_de_demonstration()


@pytest.fixture
def service(depot, horloge):
    """Le Service seul, sans HTTP."""
    return ServiceReservation(depot, horloge)


@pytest.fixture
def client(depot, horloge):
    """Un client qui envoie de vraies requêtes HTTP à l'API."""
    return TestClient(creer_app(depot, horloge))
