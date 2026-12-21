"""US-02 — Règles de disponibilité d'une voiture : REQ-F-16, RM-12 et RM-16.

Chaque règle est une fonction pure (sans Dépôt, sans HTTP). Le Service lit les données,
puis appelle ces fonctions pour chaque voiture de la catégorie demandée.
"""
import datetime

ECART_MINIMUM = datetime.timedelta(hours=2)   # RM-12


def est_retiree(voiture):
    """RM-16 : une voiture retirée (vendue, RM-17) n'est jamais attribuée."""
    return voiture.statut == "retirée"


def est_en_entretien(entretiens, debut, fin):
    """RM-16 : l'entretien va de son premier jour à 00h00 jusqu'à la fin de son dernier jour
    (le dernier jour est INCLUS). Vrai si la demande en touche une partie."""
    for entretien in entretiens:
        commence = datetime.datetime.combine(entretien.debut, datetime.time.min, debut.tzinfo)
        finit = datetime.datetime.combine(entretien.fin + datetime.timedelta(days=1),
                                          datetime.time.min, debut.tzinfo)
        if debut < finit and commence < fin:
            return True
    return False


def chevauche(debut, fin, reservation):
    """REQ-F-16 : vrai si la demande et la réservation ont un moment en commun, même partiel,
    ou si l'une englobe l'autre. Deux périodes se chevauchent quand chacune commence avant
    la fin de l'autre ; une période qui commence quand l'autre finit ne chevauche pas."""
    return debut < reservation.dateFinPrevue and reservation.dateDebut < fin


def trop_proche(debut, fin, reservation):
    """RM-12 : vrai si la demande ne laisse pas 2 h entre elle et la réservation, avant comme
    après. Exactement 2 h est accepté (rendue à 10h00, elle peut repartir à 12h00, pas à 11h59).
    Les deux périodes élargies de 2 h se chevauchent, sans que les périodes elles-mêmes le fassent."""
    return (debut < reservation.dateFinPrevue + ECART_MINIMUM
            and reservation.dateDebut < fin + ECART_MINIMUM)
