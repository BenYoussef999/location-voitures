"""US-02 — Règles de prix (RM-05 à RM-09). Fichier de P3.

Chaque règle est une fonction séparée ; P4 appelle calculer_prix() dans
Service.reserver(), après avoir trouvé une voiture libre (étape 8 du diagramme).
"""
from datetime import datetime, time, timedelta

TARIFS = {"A": 80, "B": 120, "C": 180}  # RM-05, en DT par jour


def tarif_journalier(categorie: str) -> int:
    """RM-05 : tarif journalier de la catégorie."""
    return TARIFS[categorie]


def nombre_de_jours(debut: datetime, fin: datetime) -> int:
    """RM-06 : une journée commencée est due (24 h = 1 jour, 24 h 01 = 2 jours)."""
    duree = fin - debut
    jours, reste = divmod(duree, timedelta(days=1))
    return jours + (1 if reste > timedelta(0) else 0)


def plafonner_week_end(jours: int, debut: datetime, fin: datetime) -> int:
    """RM-09 : pris le vendredi dès 17h00 et rendu au plus tard le lundi 9h00 -> 2 jours maximum."""
    pris_vendredi_soir = debut.weekday() == 4 and debut.time() >= time(17, 0)
    lundi_9h = (debut + timedelta(days=3)).replace(hour=9, minute=0, second=0, microsecond=0)
    if pris_vendredi_soir and fin <= lundi_9h:
        return min(jours, 2)
    return jours


def remise_pourcent(jours: int, remise_perdue: bool = False) -> int:
    """RM-08 : 10 % à partir de 7 jours comptés. remise_perdue (RM-10) est fourni par P4."""
    if jours >= 7 and not remise_perdue:
        return 10
    return 0


def calculer_prix(categorie: str, debut: datetime, fin: datetime, remise_perdue: bool = False) -> dict:
    """RM-07 : prix des jours = jours comptés x tarif, moins la remise éventuelle."""
    jours = plafonner_week_end(nombre_de_jours(debut, fin), debut, fin)   # RM-06 puis RM-09
    tarif = tarif_journalier(categorie)                                    # RM-05
    remise = remise_pourcent(jours, remise_perdue)                         # RM-08
    prix = round(jours * tarif * (100 - remise) / 100, 3)                  # RM-07
    return {"nombreJours": jours, "tarifJournalier": tarif, "remisePourcent": remise, "prixAnnonce": prix}