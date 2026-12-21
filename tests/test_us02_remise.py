"""US-02 — RM-10 : la perte de remise après un retour en retard (exemples 21 et 22).

Nadia a rendu une voiture le 10 oct. 2026 avec 3 h de retard (conftest.py). Elle perd la
remise de 10 % pendant 90 jours : jusqu'au 7 janv. 2027 inclus. Le 8 janv., elle la retrouve.
"""
import datetime

import pytest

from app.modeles import HEURE_TUNIS, Reservation
from app.remise import est_en_retard, remise_perdue

DEBUT = datetime.datetime(2026, 10, 8, 10, tzinfo=HEURE_TUNIS)
FIN_PREVUE = datetime.datetime(2026, 10, 10, 10, tzinfo=HEURE_TUNIS)


def retour(heures_de_retard, jour=datetime.date(2026, 10, 10)):
    """Une location rendue avec ce retard sur l'heure prévue, le jour indiqué."""
    rendu = datetime.datetime.combine(jour, datetime.time(10), HEURE_TUNIS) \
        + datetime.timedelta(hours=heures_de_retard)
    return Reservation(client="Nadia", categorie="B", voiture="B1", dateDebut=DEBUT,
                       dateFinPrevue=FIN_PREVUE.replace(year=jour.year, month=jour.month, day=jour.day),
                       prixAnnonce=240, dateRetour=rendu)


# --- « plus de 2 heures » : les limites ---

def test_exactement_2_heures_de_retard_n_est_pas_un_retard():
    assert est_en_retard(retour(2)) is False


def test_2_heures_et_1_minute_est_un_retard():
    assert est_en_retard(retour(2 + 1 / 60)) is True


def test_rendue_en_avance_n_est_pas_un_retard():
    assert est_en_retard(retour(-3)) is False


# --- « 90 jours » : les limites (retour le 10 oct. 2026) ---

def test_remise_perdue_la_veille_du_90e_jour():
    assert remise_perdue([retour(3)], datetime.date(2027, 1, 7)) is True


def test_remise_retrouvee_le_90e_jour():
    assert remise_perdue([retour(3)], datetime.date(2027, 1, 8)) is False


def test_exemple_de_l_enonce_retour_le_1er_mars_remise_retrouvee_le_30_mai():
    mars = retour(3, jour=datetime.date(2026, 3, 1))
    assert remise_perdue([mars], datetime.date(2026, 5, 29)) is True
    assert remise_perdue([mars], datetime.date(2026, 5, 30)) is False


def test_un_retard_de_moins_de_2_heures_ne_fait_rien_perdre():
    assert remise_perdue([retour(1)], datetime.date(2026, 11, 28)) is False


def test_aucun_retour_aucune_perte():
    assert remise_perdue([], datetime.date(2026, 11, 28)) is False


def test_un_vieux_retard_ne_compte_plus_mais_un_recent_oui():
    vieux = retour(3, jour=datetime.date(2026, 1, 5))
    assert remise_perdue([vieux, retour(3)], datetime.date(2026, 11, 28)) is True
    assert remise_perdue([vieux], datetime.date(2026, 11, 28)) is False


# --- les exemples 21 et 22, avec le prix ---

def corps(nom="Nadia"):
    return {"categorie": "B", "dateDebut": "2027-01-11T09:00:00+01:00",
            "dateFin": "2027-01-18T09:00:00+01:00",
            "client": {"nom": nom, "type": "particulier",
                       "dateNaissance": "1991-05-12", "dateObtentionPermis": "2015-06-20"}}


@pytest.mark.parametrize("jour, prix", [("2027-01-07", 840), ("2027-01-08", 756)],
                         ids=["exemple 21 : remise perdue", "exemple 22 : remise retrouvée"])
def test_prix_des_exemples_21_et_22(client, horloge, jour, prix):
    horloge.jour = datetime.date.fromisoformat(jour)
    reponse = client.post("/reservations", json=corps())
    assert reponse.status_code == 201
    assert reponse.json()["prixAnnonce"] == prix


def test_un_autre_client_garde_sa_remise_le_7_janvier(client, horloge):
    """La perte est personnelle : Sami n'a jamais rendu de voiture en retard."""
    horloge.jour = datetime.date(2027, 1, 7)
    reponse = client.post("/reservations", json=corps(nom="Sami"))
    assert reponse.json()["prixAnnonce"] == 756
