import numpy as np
import pandas as pd
import pytest

from analisis.contabilidad import descomponer, unir
from datos.descargar import estructura_edades


def _pais(iso, años, pop, w, emp, y):
    edades = pd.DataFrame({"iso3": iso, "anio": años, "pop": pop, "p0_14": 0, "p15_64": w, "p65": 0, "p0": 0})
    pwt = pd.DataFrame({"countrycode": iso, "year": años, "rgdpna": y, "emp": emp})
    return edades, pwt


def test_la_descomposicion_suma_el_total_y_aisla_el_bono():
    # Producto por trabajador y participación constantes: todo el crecimiento es bono.
    años = [1980, 1990]
    pop = np.array([1000.0, 1000.0])           # miles
    w = np.array([500.0, 600.0])               # miles
    emp = w * 0.8 / 1e3                         # millones, participación fija
    y = emp * 10.0                              # millones, producto por trabajador fijo
    d = unir(*_pais("AAA", años, pop, w, emp, y))
    r = descomponer(d, "AAA", 1980, 1990)
    suma = r["producto_por_trabajador"] + r["participacion_laboral"] + r["bono_estructura_edades"]
    assert suma == pytest.approx(r["crecimiento_y_por_persona"])
    assert r["parte_bono"] == pytest.approx(1.0)
    assert r["bono_estructura_edades"] == pytest.approx(np.log(1.2) / 10)


def test_faltan_datos_avisa():
    d = unir(*_pais("AAA", [1980], np.array([1.0]), np.array([1.0]), np.array([1.0]), np.array([1.0])))
    with pytest.raises(ValueError):
        descomponer(d, "AAA", 1980, 1990)


def test_estructura_de_edades_agrupa_y_calcula_la_proporcion():
    filas = []
    for edad in range(0, 101):
        filas.append({"LocTypeName": "Country/Area", "ISO3_code": "AAA", "Time": 2000, "AgeGrpStart": edad, "PopTotal": 1.0})
    filas.append({"LocTypeName": "Region", "ISO3_code": None, "Time": 2000, "AgeGrpStart": 30, "PopTotal": 99.0})
    t = estructura_edades(pd.DataFrame(filas))
    fila = t.iloc[0]
    assert len(t) == 1
    assert (fila.p0_14, fila.p15_64, fila.p65) == (15, 50, 36)
    assert fila.waps == pytest.approx(50 / 101)
    assert fila.p0 == 1
