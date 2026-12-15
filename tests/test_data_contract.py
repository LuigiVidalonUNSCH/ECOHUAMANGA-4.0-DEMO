from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
APPROVED = {f"050{i:02d}" for i in range(101, 117)}

def test_generation_has_exact_approved_codes_in_latest_year():
    d = pd.read_csv(ROOT / "data/generacion_residuos_2014_2024.csv", sep=";", encoding="cp1252", dtype={"UBIGEO": str})
    d["UBIGEO"] = d.UBIGEO.str.zfill(6)
    d = d[(d.DEPARTAMENTO.str.strip().str.upper() == "AYACUCHO") & (d.PROVINCIA.str.strip().str.upper() == "HUAMANGA")]
    latest = d[d.PERIODO == d.PERIODO.max()]
    assert set(latest.UBIGEO) == APPROVED
    assert latest.UBIGEO.nunique() == 16

def test_composition_has_exact_approved_codes_in_latest_year():
    d = pd.read_csv(ROOT / "data/composicion_residuos_2019_2024.csv", sep=";", encoding="cp1252", dtype={"UBIGEO": str})
    d["UBIGEO"] = d.UBIGEO.str.zfill(6)
    d = d[(d.DEPARTAMENTO.str.strip().str.upper() == "AYACUCHO") & (d.PROVINCIA.str.strip().str.upper() == "HUAMANGA")]
    latest = d[d.PERIODO == d.PERIODO.max()]
    assert set(latest.UBIGEO) == APPROVED
    assert latest.UBIGEO.nunique() == 16
