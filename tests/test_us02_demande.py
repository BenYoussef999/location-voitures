import datetime

import pytest


from app.regles_demande import verifier_age, verifier_duree, verifier_particulier, verifier_permis
from app.service import RegleNonRespectee


def test_exemple_16_societe_refusee():
    """Exemple 16 : le client est une société, RM-01, code 400."""
    with pytest.raises(RegleNonRespectee) as refus:
        verifier_particulier("société")
    assert "RM-01" in str(refus.value)


def test_particulier_accepte():
    """Un particulier passe cette règle sans erreur."""
    verifier_particulier("particulier")


def test_exemple_17_20_ans_refuse():
    """Exemple 17 et critère 5 : né le 15 déc. 2005, location le 14 déc. 2026 = 20 ans, RM-02, code"" 400."""
    with pytest.raises(RegleNonRespectee) as refus:
        verifier_age(datetime.date(2005, 12, 15), datetime.date(2026, 12, 14))
    assert "RM-02" in str(refus.value)


def test_exemple_18_21_ans_le_jour_meme_accepte():
    """Exemple 18 : né le 14 déc. 2005, location le 14 déc. 2026 = 21 ans révolus, accepté."""
    verifier_age(datetime.date(2005, 12, 14), datetime.date(2026, 12, 14))

def test_exemple_19_permis_exactement_2_ans_refuse():
    """Exemple 19 : permis obtenu le 14 déc. 2024, location le 14 déc. 2026 = exactement 2 ans, RM-03, code 400."""
    with pytest.raises(RegleNonRespectee) as refus:
        verifier_permis(datetime.date(2024, 12, 14), datetime.date(2026, 12, 14))
    assert "RM-03" in str(refus.value)


def test_exemple_20_permis_plus_de_2_ans_accepte():
    """Exemple 20 : permis obtenu le 13 déc. 2024, location le 14 déc. 2026 = plus de 2 ans, accepté."""
    verifier_permis(datetime.date(2024, 12, 13), datetime.date(2026, 12, 14))

    

def test_exemple_11_30_jours_accepte():
    """Exemple 11 : lun. 14 déc. 09h00 → mer. 13 janv. 2027 09h00 = 30 jours, accepté."""
    verifier_duree(datetime.datetime(2026, 12, 14, 9, 0), datetime.datetime(2027, 1, 13, 9, 0))


def test_exemple_12_31_jours_refuse():
    """Exemple 12 et critère 6 : 14 déc. 09h00 → jeu. 14 janv. 2027 09h00 = 31 jours, RM-04, code 400."""
    with pytest.raises(RegleNonRespectee) as refus:
        verifier_duree(datetime.datetime(2026, 12, 14, 9, 0), datetime.datetime(2027, 1, 14, 9, 0))
    assert "RM-04" in str(refus.value)


def test_30_jours_et_1_minute_refuse():
    """RM-06 : 30 jours et 1 minute = 31 jours comptés, refusé."""
    with pytest.raises(RegleNonRespectee) as refus:
        verifier_duree(datetime.datetime(2026, 12, 14, 9, 0), datetime.datetime(2027, 1, 13, 9, 1))
    assert "RM-04" in str(refus.value)