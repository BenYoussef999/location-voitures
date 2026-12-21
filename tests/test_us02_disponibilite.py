"""US-02 — Disponibilité (REQ-F-16, RM-12, RM-16) : exemples 1, 2, 3, 4, 5 et 8, critères 2, 3 et 4.

Les exemples ont déjà leurs tests dans test_us02_exemples.py. Ici : les critères d'acceptation
avec leurs valeurs exactes, les limites de chaque règle, et le cas de la double réservation.
"""
import datetime

import pytest

from app.disponibilite import chevauche, est_en_entretien, est_retiree, trop_proche
from app.modeles import HEURE_TUNIS, Entretien, Reservation, Voiture


def le(jour, heure, minute=0):
    """Un moment à l'heure de Tunis : le("2026-12-09", 10) = 9 déc. 2026 10h00."""
    return datetime.datetime.combine(datetime.date.fromisoformat(jour), datetime.time(heure, minute), HEURE_TUNIS)


def reservation(debut, fin):
    return Reservation(client="Autre client", categorie="A", voiture="A1",
                       dateDebut=debut, dateFinPrevue=fin, prixAnnonce=160)


def corps(categorie, debut, fin, nom="Sami"):
    return {"categorie": categorie, "dateDebut": debut, "dateFin": fin,
            "client": {"nom": nom, "type": "particulier",
                       "dateNaissance": "1991-05-12", "dateObtentionPermis": "2015-06-20"}}


# --- Critères d'acceptation 2, 3 et 4 (Étant donné / Quand / Alors) ---

def test_critere_2_chevauchement_refuse(client):
    # Étant donné : A1 réservée du lundi 7 déc. 2026 10h00 au mercredi 9 déc. 2026 10h00 (conftest.py)
    # Quand : je demande la catégorie A du mardi 8 déc. 08h00 au jeudi 10 déc. 08h00
    reponse = client.post("/reservations", json=corps("A", "2026-12-08T08:00:00+01:00", "2026-12-10T08:00:00+01:00"))
    # Alors : refusée, et le message dit qu'aucune voiture de cette catégorie n'est disponible sur cette période
    assert reponse.status_code == 409
    message = reponse.json()["message"].lower()
    assert "aucune voiture de catégorie a n'est disponible sur cette période" in message


def test_critere_3_moins_de_2_heures_entre_deux_locations(client):
    # Étant donné : A1 doit être rendue le mercredi 9 déc. 2026 à 10h00
    # Quand : je demande la catégorie A du mercredi 9 déc. 11h00 au vendredi 11 déc. 11h00
    reponse = client.post("/reservations", json=corps("A", "2026-12-09T11:00:00+01:00", "2026-12-11T11:00:00+01:00"))
    # Alors : refusée, et le message dit qu'il faut au moins 2 heures entre deux locations d'une même voiture
    assert reponse.status_code == 409
    assert "il faut au moins 2 heures entre deux locations d'une même voiture" in reponse.json()["message"].lower()


def test_critere_4_voiture_en_entretien(client):
    # Étant donné : C1 en entretien du 14 au 16 déc. 2026 inclus
    # Quand : je demande la catégorie C du mardi 15 déc. 10h00 au jeudi 17 déc. 10h00
    reponse = client.post("/reservations", json=corps("C", "2026-12-15T10:00:00+01:00", "2026-12-17T10:00:00+01:00"))
    # Alors : refusée, et le message dit qu'aucune voiture de cette catégorie n'est disponible
    assert reponse.status_code == 409
    message = reponse.json()["message"].lower()
    assert "aucune voiture de catégorie c n'est disponible" in message
    assert "rm-16" in message


# --- REQ-F-16 : le chevauchement ---

def test_une_demande_qui_englobe_la_reservation_chevauche():   # exemple 3
    assert chevauche(le("2026-12-06", 10), le("2026-12-10", 10), reservation(le("2026-12-07", 10), le("2026-12-09", 10)))


def test_une_demande_dans_la_reservation_chevauche():
    assert chevauche(le("2026-12-08", 10), le("2026-12-08", 12), reservation(le("2026-12-07", 10), le("2026-12-09", 10)))


@pytest.mark.parametrize("debut, fin", [
    (le("2026-12-05", 10), le("2026-12-07", 10)),    # finit quand la réservation commence
    (le("2026-12-09", 10), le("2026-12-11", 10)),    # commence quand la réservation finit
])
def test_deux_periodes_qui_se_touchent_ne_se_chevauchent_pas(debut, fin):
    assert not chevauche(debut, fin, reservation(le("2026-12-07", 10), le("2026-12-09", 10)))


# --- RM-12 : 2 heures entre deux locations (rendue 9 déc. 10h00, repart au plus tôt à 12h00) ---

@pytest.mark.parametrize("debut, trop_pres", [
    (le("2026-12-09", 11, 59), True),     # 1 h 59 après le retour
    (le("2026-12-09", 12, 0), False),     # exactement 2 h : accepté (exemple 4)
    (le("2026-12-09", 11, 0), True),      # exemple 5
])
def test_rm_12_apres_une_location(debut, trop_pres):
    existante = reservation(le("2026-12-07", 10), le("2026-12-09", 10))
    assert trop_proche(debut, debut + datetime.timedelta(days=2), existante) is trop_pres


@pytest.mark.parametrize("fin, trop_pres", [
    (le("2026-12-07", 8, 1), True),       # rendue 1 h 59 avant le départ suivant
    (le("2026-12-07", 8, 0), False),      # exactement 2 h avant : accepté
])
def test_rm_12_avant_une_location(fin, trop_pres):
    existante = reservation(le("2026-12-07", 10), le("2026-12-09", 10))
    assert trop_proche(fin - datetime.timedelta(days=1), fin, existante) is trop_pres


# --- RM-16 : entretien (14 au 16 déc. inclus) et voiture retirée ---

@pytest.mark.parametrize("debut, fin, en_entretien", [
    (le("2026-12-12", 10), le("2026-12-14", 9), True),     # finit le 14 au matin : touche le premier jour
    (le("2026-12-12", 10), le("2026-12-13", 23, 59), False),   # finit la veille
    (le("2026-12-16", 18), le("2026-12-18", 10), True),    # commence le dernier jour : inclus
    (le("2026-12-17", 0), le("2026-12-18", 10), False),    # commence le lendemain
])
def test_rm_16_entretien_du_14_au_16_inclus(debut, fin, en_entretien):
    entretiens = [Entretien(voiture="C1", debut=datetime.date(2026, 12, 14), fin=datetime.date(2026, 12, 16))]
    assert est_en_entretien(entretiens, debut, fin) is en_entretien


def test_rm_16_voiture_retiree():
    assert est_retiree(Voiture(immatriculation="C9", categorie="C", statut="retirée")) is True
    assert est_retiree(Voiture(immatriculation="C1", categorie="C")) is False


# --- Le Service, avec plusieurs voitures ---

def test_une_voiture_retiree_n_est_jamais_attribuee(client, depot):
    depot.ajouter_voiture(Voiture(immatriculation="C2", categorie="C", statut="retirée"))
    reponse = client.post("/reservations", json=corps("C", "2026-12-20T10:00:00+01:00", "2026-12-22T10:00:00+01:00"))
    assert reponse.status_code == 201
    assert reponse.json()["voiture"] == "C1"


def test_seules_les_retirees_et_en_entretien_donnent_rm_16(client, depot):
    depot.ajouter_voiture(Voiture(immatriculation="C2", categorie="C", statut="retirée"))
    reponse = client.post("/reservations", json=corps("C", "2026-12-15T10:00:00+01:00", "2026-12-17T10:00:00+01:00"))
    assert reponse.status_code == 409
    assert "RM-16" in reponse.json()["message"]


def test_la_deuxieme_voiture_est_attribuee_quand_la_premiere_est_prise(client):
    """B1 et B2 sont libres : deux clients qui demandent la même période reçoivent deux voitures
    différentes, et un troisième est refusé (jamais deux réservations sur la même voiture)."""
    demande = corps("B", "2026-12-07T10:00:00+01:00", "2026-12-09T10:00:00+01:00")
    premiere = client.post("/reservations", json=demande)
    deuxieme = client.post("/reservations", json=demande)
    troisieme = client.post("/reservations", json=demande)
    assert [premiere.status_code, deuxieme.status_code, troisieme.status_code] == [201, 201, 409]
    assert {premiere.json()["voiture"], deuxieme.json()["voiture"]} == {"B1", "B2"}
    assert "REQ-F-16" in troisieme.json()["message"]


def test_une_reservation_creee_bloque_la_voiture_pour_la_suivante(client, depot):
    """Le test du critère 1 (TP4) : une fois réservée, la voiture n'est plus libre."""
    client.post("/reservations", json=corps("C", "2026-12-20T10:00:00+01:00", "2026-12-22T10:00:00+01:00"))
    suite = client.post("/reservations", json=corps("C", "2026-12-21T10:00:00+01:00", "2026-12-23T10:00:00+01:00"))
    assert suite.status_code == 409
    assert [r.voiture for r in depot.lire_reservations("C1")] == ["C1"]
