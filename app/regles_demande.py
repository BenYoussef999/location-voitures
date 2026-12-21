
from app.service import RegleNonRespectee


def verifier_particulier(type_client):
    """RM-01 : seuls les particuliers peuvent louer."""
    if type_client != "particulier":
        raise RegleNonRespectee("Seuls les particuliers peuvent louer une voiture (RM-01).")

def verifier_age(date_naissance, premier_jour):
    """RM-02 : 21 ans révolus au premier jour de la location."""
    age = premier_jour.year - date_naissance.year
    if (premier_jour.month, premier_jour.day) < (date_naissance.month, date_naissance.day):
        age -= 1  # l'anniversaire n'est pas encore passé
    if age < 21:
        raise RegleNonRespectee("Il faut avoir 21 ans révolus au premier jour de la location (RM-02).")

def verifier_permis(date_permis, premier_jour):
    """RM-03 : permis depuis plus de 2 ans au premier jour (exactement 2 ans = refusé)."""
    il_y_a_2_ans = (premier_jour.year - 2, premier_jour.month, premier_jour.day)
    if not il_y_a_2_ans > (date_permis.year, date_permis.month, date_permis.day):
        raise RegleNonRespectee("Il faut avoir son permis depuis plus de 2 ans au premier jour de la location (RM-03).")

    

def verifier_duree(debut, fin):
    """RM-04 : une location dure de 1 à 30 jours comptés (RM-06 : journée commencée = journée due)."""
    if fin <= debut:
        raise RegleNonRespectee("Le retour doit être après le départ (RM-04).")
    duree = fin - debut
    jours = duree.days + (1 if duree.seconds else 0)  # 24 h 01 = 2 jours
    if jours > 30:
        raise RegleNonRespectee("Une location dure au maximum 30 jours (RM-04).")