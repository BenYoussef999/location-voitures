"""RM-10 — Perte de la remise de 10 % après un retour en retard.

Retour avec plus de 2 heures de retard : le client perd la remise sur toutes les
réservations faites dans les 90 jours suivant ce retour (retour en retard le 1er mars :
remise retrouvée pour une réservation faite à partir du 30 mai). Exemples 21 et 22.
"""
import datetime

RETARD_MAXIMUM = datetime.timedelta(hours=2)   # « plus de 2 heures » : exactement 2 h n'est pas en retard
DUREE_DE_LA_PERTE = datetime.timedelta(days=90)


def est_en_retard(retour):
    """Vrai si cette réservation a été rendue avec plus de 2 heures de retard.
    retour : une Reservation dont dateRetour est renseignée (depot.lire_retours)."""
    return retour.dateRetour - retour.dateFinPrevue > RETARD_MAXIMUM


def remise_perdue(retours, jour_de_la_demande):
    """Vrai si le client a perdu la remise le jour où il fait sa demande.

    retours : les réservations déjà rendues par ce client (depot.lire_retours) ;
    jour_de_la_demande : la date (datetime.date) du jour où la demande est faite."""
    return any(jour_de_la_demande < retour.dateRetour.date() + DUREE_DE_LA_PERTE
               for retour in retours if est_en_retard(retour))
