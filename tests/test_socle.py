"""Le socle : le Dépôt relit ce qu'il enregistre, et l'API respecte la forme du contrat."""
import datetime

from app.modeles import HEURE_TUNIS, Reservation

DEMANDE = {"categorie": "B",
           "dateDebut": "2026-12-07T10:00:00+01:00", "dateFin": "2026-12-09T10:00:00+01:00",
           "client": {"nom": "Sami", "type": "particulier",
                      "dateNaissance": "1991-05-12", "dateObtentionPermis": "2015-06-20"}}


def test_le_depot_relit_le_parc(depot):
    assert depot.lire_categorie("B").tarifJournalier == 120
    assert [v.immatriculation for v in depot.lire_voitures("B")] == ["B1", "B2"]
    assert depot.lire_entretiens("C1")[0].fin == datetime.date(2026, 12, 16)
    assert depot.lire_client("Sami").type == "particulier"
    assert depot.lire_client("Inconnu") is None


def test_le_depot_relit_une_reservation(depot):
    [reservation] = depot.lire_reservations("A1")
    assert reservation.dateFinPrevue == datetime.datetime(2026, 12, 9, 10, tzinfo=HEURE_TUNIS)
    assert depot.lire_retours("Autre client") == []
    assert depot.lire_retours("Nadia")[0].dateRetour.hour == 13


def test_une_reservation_annulee_ne_bloque_pas_la_voiture(depot):
    depot.enregistrer(Reservation(client="Sami", categorie="B", voiture="B2", statut="annulée",
                                  dateDebut=datetime.datetime(2026, 12, 7, 10),
                                  dateFinPrevue=datetime.datetime(2026, 12, 9, 10)))
    assert depot.lire_reservations("B2") == []


def test_la_reponse_201_a_les_champs_du_contrat(client, depot):
    reponse = client.post("/reservations", json=DEMANDE)
    assert reponse.status_code == 201
    assert set(reponse.json()) == {"client", "categorie", "voiture", "dateDebut", "dateFinPrevue",
                                   "statut", "prixAnnonce"}
    voiture = reponse.json()["voiture"]
    assert "Sami" in [r.client for r in depot.lire_reservations(voiture)]


def test_une_demande_mal_ecrite_recoit_400(client):
    for erreur in ({"categorie": "Z"}, {"dateDebut": "lundi"}, {"client": {"nom": "Sami"}}):
        reponse = client.post("/reservations", json=DEMANDE | erreur)
        assert reponse.status_code == 400
        assert reponse.json()["message"]


def test_fin_avant_debut_refusee(client):
    reponse = client.post("/reservations", json=DEMANDE | {"dateFin": "2026-12-07T09:00:00+01:00"})
    assert reponse.status_code == 400


def test_le_premier_jour_se_lit_a_l_heure_de_tunis(client):
    """23h30 UTC le 13 déc. = 0h30 le 14 déc. à Tunis : le client a déjà 21 ans (RM-02)."""
    jeune = DEMANDE["client"] | {"dateNaissance": "2005-12-14", "dateObtentionPermis": "2023-12-20"}
    reponse = client.post("/reservations", json=DEMANDE | {
        "dateDebut": "2026-12-13T23:30:00Z", "dateFin": "2026-12-16T09:00:00Z", "client": jeune})
    assert reponse.status_code == 201
