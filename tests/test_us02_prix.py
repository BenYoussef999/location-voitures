"""US-02 — Prix (RM-05 à RM-09) : exemples 6, 7, 9, 10, 11, 13, 14, 15 et critères 1, 7, 8.
Fichier de P3. test_regle n'a pas besoin de l'API ; test_contrat utilise la fixture `client` de P4."""
from datetime import datetime

import pytest

from app.prix import calculer_prix

# n°, catégorie, début, fin, jours, prix attendu (DT), code HTTP
EXEMPLES = [
    (6,  "B", "2026-12-07T10:00", "2026-12-09T10:00", 2,  240,  201),  # RM-05, RM-07
    (7,  "B", "2026-12-07T10:00", "2026-12-08T10:01", 2,  240,  201),  # RM-06 : 24 h 01 = 2 jours
    (9,  "B", "2026-12-14T09:00", "2026-12-21T09:00", 7,  756,  201),  # RM-08 : 840 - 10 %
    (10, "B", "2026-12-14T09:00", "2026-12-20T09:00", 6,  720,  201),  # pas de remise sous 7 jours
    (11, "B", "2026-12-14T09:00", "2027-01-13T09:00", 30, 3240, 201),  # 3600 - 10 %
    (13, "B", "2026-12-04T17:00", "2026-12-07T09:00", 2,  240,  201),  # RM-09 : plafond 2 jours
    (14, "B", "2026-12-04T16:59", "2026-12-07T09:00", 3,  360,  201),  # avant 17h00 : 3 jours
    (15, "B", "2026-12-04T17:00", "2026-12-07T09:01", 3,  360,  201),  # hypothèse : pas de forfait
]


def corps(categorie, debut, fin):
    return {"categorie": categorie, "dateDebut": debut + ":00+01:00", "dateFin": fin + ":00+01:00",
            "client": {"nom": "Sami", "type": "particulier",
                       "dateNaissance": "1991-05-12", "dateObtentionPermis": "2015-06-20"}}


@pytest.mark.parametrize("n,cat,debut,fin,jours,prix,code", EXEMPLES, ids=lambda v: f"exemple {v}" if isinstance(v, int) and v < 100 else None)
def test_regle(n, cat, debut, fin, jours, prix, code):
    resultat = calculer_prix(cat, datetime.fromisoformat(debut), datetime.fromisoformat(fin))
    assert resultat["nombreJours"] == jours
    assert resultat["prixAnnonce"] == prix


@pytest.mark.parametrize("n,cat,debut,fin,jours,prix,code", EXEMPLES, ids=lambda v: f"exemple {v}" if isinstance(v, int) and v < 100 else None)
def test_contrat(client, n, cat, debut, fin, jours, prix, code):
    reponse = client.post("/reservations", json=corps(cat, debut, fin))
    assert reponse.status_code == code
    assert reponse.json()["prixAnnonce"] == prix


# --- Cas aux limites (les exemples ne les couvrent pas) ---
def test_limite_exactement_6_jours_pas_de_remise():
    assert calculer_prix("B", datetime(2026, 12, 14, 9), datetime(2026, 12, 20, 9))["remisePourcent"] == 0

def test_limite_6_jours_et_1_minute_donne_7_jours_et_remise():
    r = calculer_prix("B", datetime(2026, 12, 14, 9), datetime(2026, 12, 20, 9, 1))
    assert r["nombreJours"] == 7 and r["remisePourcent"] == 10

def test_tarifs_des_trois_categories():
    d, f = datetime(2026, 12, 7, 10), datetime(2026, 12, 8, 10)
    assert [calculer_prix(c, d, f)["prixAnnonce"] for c in "ABC"] == [80, 120, 180]

def test_week_end_plus_court_compte_normalement():
    # vendredi 17h00 -> samedi 12h00 : 1 jour, pas plus
    assert calculer_prix("B", datetime(2026, 12, 4, 17), datetime(2026, 12, 5, 12))["nombreJours"] == 1


# --- Critères d'acceptation 1, 7, 8 (Étant donné / Quand / Alors) ---
def test_critere_1_categorie_b_deux_jours_confirmee_a_240(client):
    # Étant donné : B1 et B2 libres du lundi 7 déc. 10h00 au mercredi 9 déc. 10h00
    # Quand : je réserve la catégorie B pour cette période
    reponse = client.post("/reservations", json=corps("B", "2026-12-07T10:00", "2026-12-09T10:00"))
    # Alors : confirmée immédiatement, prix annoncé 240 DT
    assert reponse.status_code == 201
    assert reponse.json()["statut"] == "confirmée"
    assert reponse.json()["prixAnnonce"] == 240

def test_critere_7_sept_jours_prix_756(client):
    reponse = client.post("/reservations", json=corps("B", "2026-12-14T09:00", "2026-12-21T09:00"))
    assert reponse.status_code == 201
    assert reponse.json()["prixAnnonce"] == 756

def test_critere_8_forfait_week_end_prix_240(client):
    reponse = client.post("/reservations", json=corps("B", "2026-12-04T17:00", "2026-12-07T09:00"))
    assert reponse.status_code == 201
    assert reponse.json()["prixAnnonce"] == 240