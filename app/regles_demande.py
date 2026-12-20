
from app.service import RegleNonRespectee


def verifier_particulier(type_client):
    """RM-01 : seuls les particuliers peuvent louer."""
    if type_client != "particulier":
        raise RegleNonRespectee("Seuls les particuliers peuvent louer une voiture (RM-01).")