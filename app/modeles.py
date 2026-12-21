"""Les classes du modèle du domaine (docs/modeles/domaine.drawio.png).
Elles servent aussi de schémas au contrat d'API (docs/api/openapi.yaml)."""
import datetime
from typing import Annotated, Literal

from pydantic import AfterValidator, BaseModel, Field

HEURE_TUNIS = datetime.timezone(datetime.timedelta(hours=1))


def a_l_heure_de_tunis(moment):
    """Toutes les dates sont ramenées à l'heure de l'agence : « le premier jour de la
    location » ou « vendredi 17h00 » se lisent à Tunis, quel que soit le décalage reçu."""
    if moment.tzinfo is None:
        return moment.replace(tzinfo=HEURE_TUNIS)
    return moment.astimezone(HEURE_TUNIS)


DateHeure = Annotated[datetime.datetime, AfterValidator(a_l_heure_de_tunis)]
CodeCategorie = Literal["A", "B", "C"]


class Categorie(BaseModel):
    code: CodeCategorie
    tarifJournalier: float  # en DT (RM-05)


class Voiture(BaseModel):
    immatriculation: str
    categorie: CodeCategorie
    statut: Literal["en service", "retirée"] = "en service"  # RM-17


class Entretien(BaseModel):
    voiture: str
    debut: datetime.date
    fin: datetime.date  # incluse (RM-16)


class Client(BaseModel):
    nom: str
    type: Literal["particulier", "société"]
    dateNaissance: datetime.date
    dateObtentionPermis: datetime.date


class Reservation(BaseModel):
    client: str
    categorie: CodeCategorie
    voiture: str
    dateDebut: DateHeure
    dateFinPrevue: DateHeure
    statut: Literal["confirmée", "annulée"] = "confirmée"
    prixAnnonce: float | None = None  # en DT ; None tant que le calcul du prix n'est pas codé
    dateRetour: DateHeure | None = Field(default=None, exclude=True)  # RM-10 ; absent du contrat


class DemandeReservation(BaseModel):
    """Ce que le client envoie avec POST /reservations."""
    categorie: CodeCategorie
    dateDebut: DateHeure
    dateFin: DateHeure
    client: Client

    model_config = {"json_schema_extra": {"examples": [{
        "categorie": "B",
        "dateDebut": "2026-12-07T10:00:00+01:00", "dateFin": "2026-12-09T10:00:00+01:00",
        "client": {"nom": "Sami", "type": "particulier",
                   "dateNaissance": "1991-05-12", "dateObtentionPermis": "2015-06-20"}}]}}


class Erreur(BaseModel):
    message: str
