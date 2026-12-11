"""Capa 1: contabilidad del bono demográfico para China y Colombia.

El producto por persona se separa en tres factores:

    Y/N = (Y/L) × (L/W) × (W/N)

Y es el PIB real (PWT, rgdpna), N la población total (WPP), L los ocupados (PWT, emp) y W la población
de 15 a 64 años (WPP). En logaritmos, el crecimiento de Y/N es la suma exacta del crecimiento de los tres
factores. El último es el bono mecánico; el del medio, la participación laboral.

Es un techo, no un efecto causal: supone que nada más responde a la estructura de edades.
"""
from __future__ import annotations

import json
from pathlib import Path

import numpy as np
import pandas as pd

RAIZ = Path(__file__).resolve().parents[1]
PAISES = {"CHN": "China", "COL": "Colombia"}
PERIODOS = [(1980, 1990), (1990, 2000), (2000, 2010), (2010, 2019), (1980, 2019)]


def unir(edades: pd.DataFrame, pwt: pd.DataFrame) -> pd.DataFrame:
    e = edades.rename(columns={"iso3": "pais"})
    p = pwt.rename(columns={"countrycode": "pais", "year": "anio"})[["pais", "anio", "rgdpna", "emp"]]
    d = e.merge(p, on=["pais", "anio"], how="inner")
    # WPP publica la población en miles; PWT, el PIB en millones y el empleo en millones de personas.
    d["N"] = d["pop"] * 1e3
    d["W"] = d["p15_64"] * 1e3
    d["L"] = d["emp"] * 1e6
    d["Y"] = d["rgdpna"] * 1e6
    return d


def descomponer(d: pd.DataFrame, pais: str, desde: int, hasta: int) -> dict:
    a = d[(d["pais"] == pais) & (d["anio"] == desde)]
    b = d[(d["pais"] == pais) & (d["anio"] == hasta)]
    if a.empty or b.empty:
        raise ValueError(f"faltan datos de {pais} en {desde} o {hasta}")
    a, b = a.iloc[0], b.iloc[0]
    años = hasta - desde
    g = lambda x0, x1: (np.log(x1) - np.log(x0)) / años  # crecimiento logarítmico anual
    total = g(a.Y / a.N, b.Y / b.N)
    prod = g(a.Y / a.L, b.Y / b.L)
    part = g(a.L / a.W, b.L / b.W)
    bono = g(a.W / a.N, b.W / b.N)
    return {
        "pais": pais, "desde": desde, "hasta": hasta,
        "crecimiento_y_por_persona": total,
        "producto_por_trabajador": prod,
        "participacion_laboral": part,
        "bono_estructura_edades": bono,
        "parte_bono": bono / total if total else None,
        "parte_bono_y_participacion": (bono + part) / total if total else None,
        "waps": [float(a.W / a.N), float(b.W / b.N)],
    }


def main() -> None:
    edades = pd.read_csv(RAIZ / "datos" / "wpp_edades.csv")
    pwt = pd.read_csv(RAIZ / "datos" / "pwt.csv")
    d = unir(edades, pwt)
    filas = [descomponer(d, p, a, b) for p in PAISES for a, b in PERIODOS]
    for f in filas:
        suma = f["producto_por_trabajador"] + f["participacion_laboral"] + f["bono_estructura_edades"]
        assert abs(suma - f["crecimiento_y_por_persona"]) < 1e-12, "la descomposición no cuadra"
    salida = RAIZ / "resultados" / "contabilidad.json"
    salida.parent.mkdir(exist_ok=True)
    salida.write_text(json.dumps({"nota": "Crecimientos logarítmicos anuales. Techo contable, no efecto causal.",
                                  "filas": filas}, indent=2, ensure_ascii=False) + "\n")
    print(pd.DataFrame(filas).round(4).to_string(index=False), flush=True)


if __name__ == "__main__":
    main()
