"""Descarga World Population Prospects 2024 y Penn World Table 11.0 y deja tablas derivadas.

Corre en GitHub Actions (el sandbox no alcanza estos sitios). Los archivos originales quedan en
datos/crudos/ (ignorado por git); al repositorio solo entran las tablas derivadas:

    datos/wpp_edades.csv  país × año: población total y por grandes grupos de edad (WPP 2024, CC BY 3.0 IGO)
    datos/pwt.csv         país × año: variables de PWT 11.0 que usa el análisis (CC BY 4.0)
    datos/control.json    tamaños, cobertura y origen de cada archivo
"""
from __future__ import annotations

import json
import os
import re
import sys
from pathlib import Path

import pandas as pd
import requests

RAIZ = Path(__file__).resolve().parent
CRUDOS = RAIZ / "crudos"
UA = {"User-Agent": "bono-demografico-china (investigacion academica; github.com/Forero25)"}

WPP_URL = ("https://population.un.org/wpp/assets/Excel%20Files/1_Indicator%20(Standard)/CSV_FILES/"
           "WPP2024_PopulationBySingleAgeSex_Medium_1950-2023.csv.gz")
PWT_DOI = "doi:10.34894/FABVLR"
DATAVERSE = "https://dataverse.nl"
PWT_COLUMNAS = ["countrycode", "country", "year", "rgdpe", "rgdpo", "rgdpna", "pop", "emp", "avh", "hc",
                "rnna", "labsh", "rtfpna", "csh_i"]


def bajar(url: str, destino: Path) -> Path:
    if destino.exists() and destino.stat().st_size > 0:
        print(f"ya estaba: {destino.name}", flush=True)
        return destino
    destino.parent.mkdir(parents=True, exist_ok=True)
    print(f"bajando {url}", flush=True)
    with requests.get(url, headers=UA, stream=True, timeout=300) as r:
        r.raise_for_status()
        tmp = destino.with_suffix(destino.suffix + ".part")
        with open(tmp, "wb") as f:
            for trozo in r.iter_content(1 << 20):
                f.write(trozo)
        tmp.rename(destino)
    return destino


def estructura_edades(wpp: pd.DataFrame) -> pd.DataFrame:
    """Población total y por grupos (0-14, 15-64, 65+) por país y año, en miles como la publica WPP."""
    d = wpp[wpp["LocTypeName"] == "Country/Area"].copy()
    d = d[d["ISO3_code"].notna()]
    d["edad"] = pd.to_numeric(d["AgeGrpStart"], errors="coerce")
    d["grupo"] = pd.cut(d["edad"], [-1, 14, 64, 200], labels=["p0_14", "p15_64", "p65"])
    t = d.pivot_table(index=["ISO3_code", "Time"], columns="grupo", values="PopTotal", aggfunc="sum", observed=False)
    t = t.reset_index().rename(columns={"ISO3_code": "iso3", "Time": "anio"})
    # Tamaño de la cohorte de edad cero: el nacido vivo que sobrevive a mitad de año, base del instrumento.
    c0 = d[d["edad"] == 0].groupby(["ISO3_code", "Time"])["PopTotal"].sum().rename("p0").reset_index()
    c0 = c0.rename(columns={"ISO3_code": "iso3", "Time": "anio"})
    t = t.merge(c0, on=["iso3", "anio"], how="left")
    t["pop"] = t["p0_14"] + t["p15_64"] + t["p65"]
    t["waps"] = t["p15_64"] / t["pop"]
    return t[["iso3", "anio", "pop", "p0_14", "p15_64", "p65", "p0", "waps"]].sort_values(["iso3", "anio"])


def archivos_pwt() -> list[dict]:
    r = requests.get(f"{DATAVERSE}/api/datasets/:persistentId/", params={"persistentId": PWT_DOI}, headers=UA, timeout=60)
    r.raise_for_status()
    return r.json()["data"]["latestVersion"]["files"]


def elegir_pwt(archivos: list[dict]) -> dict:
    """El archivo principal de datos: un Excel o Stata cuyo nombre empieza por pwt y no es documentación."""
    principal = re.compile(r"^pwt\d+\.(dta|xlsx)$", re.I)  # pwt110.dta o pwt110.xlsx, no los anexos
    cand = [f["dataFile"] for f in archivos if principal.match(f["dataFile"]["filename"])]
    if not cand:
        nombres = [f["dataFile"]["filename"] for f in archivos]
        sys.exit(f"No encontré el archivo principal de PWT entre: {nombres}")
    cand.sort(key=lambda f: (not f["filename"].lower().endswith(".dta"), -f.get("filesize", 0)))
    return cand[0]


def leer_pwt(ruta: Path) -> pd.DataFrame:
    if ruta.suffix == ".dta":
        return pd.read_stata(ruta)
    return pd.read_excel(ruta, sheet_name="Data")


def main() -> None:
    control: dict = {}
    wpp_ruta = bajar(WPP_URL, CRUDOS / "wpp_single_age.csv.gz")
    wpp = pd.read_csv(wpp_ruta, usecols=["LocTypeName", "ISO3_code", "Time", "AgeGrpStart", "PopTotal"], low_memory=False)
    edades = estructura_edades(wpp)
    edades.to_csv(RAIZ / "wpp_edades.csv", index=False, float_format="%.6g")
    control["wpp"] = {"url": WPP_URL, "licencia": "CC BY 3.0 IGO", "filas": len(edades),
                      "paises": int(edades["iso3"].nunique()), "anios": [int(edades["anio"].min()), int(edades["anio"].max())]}

    archivos = archivos_pwt()
    f = elegir_pwt(archivos)
    pwt_ruta = bajar(f"{DATAVERSE}/api/access/datafile/{f['id']}", CRUDOS / f["filename"])
    pwt = leer_pwt(pwt_ruta)
    faltan = [c for c in PWT_COLUMNAS if c not in pwt.columns]
    if faltan:
        sys.exit(f"PWT no trae {faltan}; columnas: {list(pwt.columns)[:40]}")
    pwt = pwt[PWT_COLUMNAS]
    pwt.to_csv(RAIZ / "pwt.csv", index=False, float_format="%.6g")
    control["pwt"] = {"doi": PWT_DOI, "archivo": f["filename"], "licencia": "CC BY 4.0", "filas": len(pwt),
                      "paises": int(pwt["countrycode"].nunique()), "anios": [int(pwt["year"].min()), int(pwt["year"].max())]}

    (RAIZ / "control.json").write_text(json.dumps(control, indent=2, ensure_ascii=False) + "\n")
    print(json.dumps(control, indent=2, ensure_ascii=False), flush=True)


if __name__ == "__main__":
    os.environ.setdefault("PYTHONUNBUFFERED", "1")
    main()
