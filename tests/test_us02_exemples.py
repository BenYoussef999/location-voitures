"""US-02 — Réserver une catégorie : un test par exemple de la story
(docs/stories/US-02-reserver-une-categorie.md, tableau des exemples)."""
import datetime

import pytest

from app.erreurs import Conflit, RegleNonRespectee
from app.modeles import DemandeReservation

# Chaque exemple est fait par Sami, sauf ce que la dernière colonne change.
SAMI = {"nom": "Sami", "type": "particulier",
        "dateNaissance": "1991-05-12", "dateObtentionPermis": "2015-06-20"}
SOCIETE = {"type": "société"}
NE_LE_15_DEC_2005 = {"dateNaissance": "2005-12-15", "dateObtentionPermis": "2023-12-20"}
NE_LE_14_DEC_2005 = {"dateNaissance": "2005-12-14", "dateObtentionPermis": "2023-12-20"}
PERMIS_14_DEC_2024 = {"dateObtentionPermis": "2024-12-14"}
PERMIS_13_DEC_2024 = {"dateObtentionPermis": "2024-12-13"}
EN_RETARD = {"nom": "Nadia"}  # a rendu une voiture avec 3 h de retard le 10 oct. 2026 (conftest.py)

AUJOURDHUI = "2026-11-28"

EXEMPLES = [
    # n° cat. début               fin                 attendu : prix en DT, ou règle du refus
    #                                                             code  client              demande faite le
    (1,  "A", "2026-12-07T10:00", "2026-12-09T10:00", "REQ-F-16", 409, {},                 AUJOURDHUI),
    (2,  "A", "2026-12-08T08:00", "2026-12-10T08:00", "REQ-F-16", 409, {},                 AUJOURDHUI),
    (3,  "A", "2026-12-06T10:00", "2026-12-10T10:00", "REQ-F-16", 409, {},                 AUJOURDHUI),
    (4,  "A", "2026-12-09T12:00", "2026-12-11T12:00", 160,        201, {},                 AUJOURDHUI),
    (5,  "A", "2026-12-09T11:00", "2026-12-11T11:00", "RM-12",    409, {},                 AUJOURDHUI),
    (6,  "B", "2026-12-07T10:00", "2026-12-09T10:00", 240,        201, {},                 AUJOURDHUI),
    (7,  "B", "2026-12-07T10:00", "2026-12-08T10:01", 240,        201, {},                 AUJOURDHUI),
    (8,  "C", "2026-12-15T10:00", "2026-12-17T10:00", "RM-16",    409, {},                 AUJOURDHUI),
    (9,  "B", "2026-12-14T09:00", "2026-12-21T09:00", 756,        201, {},                 AUJOURDHUI),
    (10, "B", "2026-12-14T09:00", "2026-12-20T09:00", 720,        201, {},                 AUJOURDHUI),
    (11, "B", "2026-12-14T09:00", "2027-01-13T09:00", 3240,       201, {},                 AUJOURDHUI),
    (12, "B", "2026-12-14T09:00", "2027-01-14T09:00", "RM-04",    400, {},                 AUJOURDHUI),
    (13, "B", "2026-12-04T17:00", "2026-12-07T09:00", 240,        201, {},                 AUJOURDHUI),
    (14, "B", "2026-12-04T16:59", "2026-12-07T09:00", 360,        201, {},                 AUJOURDHUI),
    (15, "B", "2026-12-04T17:00", "2026-12-07T09:01", 360,        201, {},                 AUJOURDHUI),  # hypothèse de la question ouverte
    (16, "B", "2026-12-14T09:00", "2026-12-17T09:00", "RM-01",    400, SOCIETE,            AUJOURDHUI),
    (17, "B", "2026-12-14T09:00", "2026-12-17T09:00", "RM-02",    400, NE_LE_15_DEC_2005,  AUJOURDHUI),
    (18, "B", "2026-12-14T09:00", "2026-12-17T09:00", 360,        201, NE_LE_14_DEC_2005,  AUJOURDHUI),
    (19, "B", "2026-12-14T09:00", "2026-12-17T09:00", "RM-03",    400, PERMIS_14_DEC_2024, AUJOURDHUI),
    (20, "B", "2026-12-14T09:00", "2026-12-17T09:00", 360,        201, PERMIS_13_DEC_2024, AUJOURDHUI),
    (21, "B", "2027-01-11T09:00", "2027-01-18T09:00", 840,        201, EN_RETARD,          "2027-01-07"),
    (22, "B", "2027-01-11T09:00", "2027-01-18T09:00", 756,        201, EN_RETARD,          "2027-01-08"),
]

par_exemple = pytest.mark.parametrize(
    "n, categorie, debut, fin, attendu, code, client_modifie, faite_le", EXEMPLES,
    ids=[f"exemple {e[0]}" for e in EXEMPLES])


def demande_json(categorie, debut, fin, client_modifie):
    """La demande, écrite comme dans le contrat d'API."""
    return {"categorie": categorie, "dateDebut": f"{debut}:00+01:00", "dateFin": f"{fin}:00+01:00",
            "client": SAMI | client_modifie}


@par_exemple
def test_regle(service, horloge, n, categorie, debut, fin, attendu, code, client_modifie, faite_le):
    """Le Service, sans HTTP : le bon prix, ou le refus pour la bonne règle."""
    horloge.jour = datetime.date.fromisoformat(faite_le)
    demande = DemandeReservation(**demande_json(categorie, debut, fin, client_modifie))
    if code == 201:
        reservation = service.reserver(demande)
        assert reservation.statut == "confirmée"
        assert reservation.prixAnnonce == pytest.approx(attendu)
    else:
        with pytest.raises((RegleNonRespectee, Conflit)) as refus:
            service.reserver(demande)
        assert attendu in str(refus.value)


@par_exemple
def test_contrat(client, horloge, n, categorie, debut, fin, attendu, code, client_modifie, faite_le):
    """L'API : même demande, même code HTTP que dans la story."""
    horloge.jour = datetime.date.fromisoformat(faite_le)
    reponse = client.post("/reservations", json=demande_json(categorie, debut, fin, client_modifie))
    assert reponse.status_code == code
