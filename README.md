# Matrículas de educación superior en Los Ríos (2021)

Análisis estadístico en Python de la matrícula de educación superior en la Región de Los Ríos, Chile: quiénes estudian, dónde, cuánto cuesta y cómo se relacionan la matrícula, el arancel y la duración de las carreras.

## Contenido

| Archivo | Qué hace |
|---|---|
| `preparar_datos.py` | Filtra y prepara la base oficial |
| `01_analisis_exploratorio.ipynb` | Frecuencias, tendencia central, dispersión y comparación de aranceles y edades |
| `02_correlacion_y_probabilidad.ipynb` | Correlación, regresión lineal y probabilidades |

## Qué se aplica

pandas para preparar y resumir los datos, matplotlib para los gráficos, covarianza, correlación de Pearson, regresión lineal, R² y probabilidad condicional.

## Cómo ejecutarlo

```bash
python -m venv .venv
.venv/bin/pip install -r requirements.txt
```

## Datos

Base pública de Matrícula en Educación Superior 2021 (SIES, Ministerio de Educación de Chile). Los datos no se incluyen en el repositorio.

1. Descarga [Matricula-Ed-Superior-2021.rar](https://datosabiertos.mineduc.cl/matricula-en-educacion-superior/) y descomprímelo.
2. Ejecuta `python preparar_datos.py ruta/al/archivo.csv`. Filtra la Región de Los Ríos (27.571 registros), deja solo las columnas que se analizan y no guarda identificadores de personas.

Fuente: elaboración propia a partir de la base publicada por el Ministerio de Educación.

## Algunos resultados

- El 55,4 % de los matriculados son mujeres y el 50,4 % estudia en universidades del CRUCH.
- Matrícula y arancel: r = 0,46 en el total, 0,31 en universidades CRUCH y 0,79 en institutos profesionales.
- El 99,72 % estudia en modalidad exclusivamente presencial.

## Sobre el proyecto

Basado en un trabajo universitario de Miguel Pasten, reorganizado después de la entrega.

## Versiones

- [v1.0.0](https://github.com/miguelpastenm-web/acad-estadistica-matriculas-los-rios/releases/tag/v1.0.0): trabajo universitario, con la planilla del curso (22.563 registros).
- [v2.0.0](https://github.com/miguelpastenm-web/acad-estadistica-matriculas-los-rios/releases/tag/v2.0.0): base oficial completa (27.571 registros), preparación reproducible y conclusiones revisadas.
- [v2.0.1](https://github.com/miguelpastenm-web/acad-estadistica-matriculas-los-rios/releases/tag/v2.0.1): historial de versiones en este README.

## Licencia

[MIT](LICENSE)
