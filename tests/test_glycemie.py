import pytest

from santestats.glycemie import (
    convertir_en_mg_dl,
    est_hyperglycemie,
)


def test_mg_dl_inchange():
    assert convertir_en_mg_dl(110, "mg/dL") == 110.0


def test_mmol_vers_mg_dl():
    assert convertir_en_mg_dl(7.0, "mmol/L") == 126.1

def test_g_l_vers_mg_dl():
    assert convertir_en_mg_dl(1.26, "g/L") == 126.0

def test_unite_inconnue():
    with pytest.raises(ValueError):
        convertir_en_mg_dl(1.1, "unités")
def test_126_est_une_hyperglycemie():
    assert est_hyperglycemie(126) is True


def test_125_9_n_est_pas_une_hyperglycemie():
    assert est_hyperglycemie(125.9) is False