# Matrículas de Educación Superior · Región de Los Ríos (2021)

Análisis estadístico en Python de 22.563 registros de estudiantes matriculados. Trabajos universitarios individuales de Miguel Pasten.

## Contenido

| Archivo | Qué hace |
|---|---|
| `01_estadistica_descriptiva.ipynb` | Tablas de frecuencia, tendencia central, dispersión y comparaciones de arancel y edad |
| `02_correlacion_y_probabilidad.ipynb` | Correlación, regresión lineal y probabilidades |

## Algunos resultados

- El 55,3 % de los matriculados son mujeres y el 50 % estudia en universidades del CRUCH.
- Matrícula y arancel: r = 0,46 en el total, 0,30 en universidades CRUCH y 0,79 en institutos profesionales.
- El 99,73 % estudia en modalidad exclusivamente presencial.

## Cómo ejecutarlo

```bash
python -m venv .venv
.venv/bin/pip install -r requirements.txt
```

Los notebooks se pueden leer con sus resultados. Para ejecutarlos hace falta la planilla `13_MATRICULAS_ED_SUPERIOR_LOS_RIOS_2021.xlsx`, que no se incluye en el repositorio.
