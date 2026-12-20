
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