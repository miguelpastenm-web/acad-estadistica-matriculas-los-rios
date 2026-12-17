"""Prepara los datos de los notebooks a partir de la base oficial del Mineduc (SIES).

Filtra la Región de Los Ríos, deja solo las columnas que se analizan y no guarda
identificadores de personas.

Uso:
    python preparar_datos.py ruta/a/Matricula_Ed_Superior_2021.csv
"""
import sys
from pathlib import Path

import pandas as pd

ANIO = 2021
REGION = "Los Ríos"
SALIDA = Path(__file__).parent / "datos" / f"matriculas_los_rios_{ANIO}.csv"

COLUMNAS = {
    "gen_alu": "GENERO",
    "fec_nac_alu": "EDAD",
    "tipo_inst_2": "TIPO DE INSTITUCION",
    "nomb_inst": "NOMBRE DE INSTITUCION",
    "modalidad": "MODALIDAD",
    "jornada": "JORNADA",
    "area_conocimiento": "AREA CONOCIMIENTO",
    "nivel_carrera_2": "NIVEL CARRERA",
    "dur_total_carr": "DURACION TOTAL CARRERA (SEMESTRES)",
    "valor_matricula": "VALOR MATRICULA (PESOS)",
    "valor_arancel": "VALOR ARANCEL (PESOS)",
    "comuna_sede": "COMUNA SEDE",
}


def main(origen):
    partes = pd.read_csv(origen, sep=";", encoding="utf-8-sig", low_memory=False,
                         usecols=[*COLUMNAS, "region_sede"], chunksize=200_000)
    datos = pd.concat(p[p["region_sede"] == REGION] for p in partes)
    datos = datos[list(COLUMNAS)].rename(columns=COLUMNAS)

    datos["GENERO"] = datos["GENERO"].map({1: "Masculino", 2: "Femenino"})
    # fec_nac_alu viene como AAAAMM; 190001 significa sin información
    nacimiento = datos["EDAD"].where(datos["EDAD"] != 190001)
    datos["EDAD"] = (ANIO - nacimiento // 100).astype("Int64")

    SALIDA.parent.mkdir(exist_ok=True)
    datos.to_csv(SALIDA, index=False)
    print(f"{len(datos)} registros guardados en {SALIDA}")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(sys.argv[1])
