# Matrículas de educación superior en Los Ríos (2021)

Análisis estadístico en Python de la matrícula de educación superior en la Región de Los Ríos, Chile: quiénes estudian, dónde, cuánto cuesta y cómo se relacionan la matrícula, el arancel y la duración de las carreras.

```mermaid
flowchart LR
    B[(Base oficial<br/>SIES 2021)] --> P[preparar_datos.py<br/>filtra Los Ríos]
    P -->|27.571 registros| E[Análisis<br/>exploratorio]
    P --> C[Correlación<br/>y probabilidad]
```

## Qué demuestra

- **Preparación de datos:** filtra la base oficial, deja solo las columnas que se analizan y no guarda identificadores de personas.
- **Estadística descriptiva:** frecuencias, tendencia central, dispersión y comparación de aranceles y edades.
- **Relación entre variables:** covarianza, correlación de Pearson, regresión lineal y R².
- **Probabilidad:** simple, conjunta y condicional.

### Algunos resultados

- El 55,4 % de los matriculados son mujeres y el 50,4 % estudia en universidades del CRUCH.
- Matrícula y arancel: r = 0,46 en el total, 0,31 en universidades CRUCH y 0,79 en institutos profesionales.
- El 99,72 % estudia en modalidad exclusivamente presencial.

## Tecnologías

| Tecnología | Uso en el proyecto |
|---|---|
| Python y pandas | Preparar y resumir los datos |
| matplotlib | Gráficos |
| Jupyter Notebook | Análisis con su código, resultados e interpretación |

## Cómo ejecutarlo

Los datos no se incluyen en el repositorio: se descargan de la fuente oficial.

1. Instala las dependencias:

   ```bash
   python -m venv .venv
   .venv/bin/pip install -r requirements.txt
   ```

2. Descarga [Matricula-Ed-Superior-2021.rar](https://datosabiertos.mineduc.cl/matricula-en-educacion-superior/) y descomprímelo.
3. Prepara los datos. El script filtra la Región de Los Ríos (27.571 registros):

   ```bash
   .venv/bin/python preparar_datos.py ruta/al/archivo.csv
   ```

4. Abre los notebooks y ejecútalos con ese entorno.

**Fuente:** elaboración propia a partir de la base pública de Matrícula en Educación Superior 2021 (SIES), publicada por el Ministerio de Educación de Chile.

## Documentación

Cada notebook explica sus cálculos y conclusiones:

| Archivo | Qué hace |
|---|---|
| [`preparar_datos.py`](preparar_datos.py) | Filtra y prepara la base oficial |
| [`01_analisis_exploratorio.ipynb`](01_analisis_exploratorio.ipynb) | Frecuencias, tendencia central, dispersión y comparación de aranceles y edades |
| [`02_correlacion_y_probabilidad.ipynb`](02_correlacion_y_probabilidad.ipynb) | Correlación, regresión lineal y probabilidades |

## Equipo

Proyecto académico, Ingeniería en Informática, Duoc UC.

Trabajo individual de **Miguel Pasten**, reorganizado después de la entrega.

## Versiones

| Versión | Qué es |
|---|---|
| [v1.0.0](https://github.com/miguelpastenm-web/acad-estadistica-matriculas-los-rios/releases/tag/v1.0.0) | Trabajo académico, con la planilla del curso (22.563 registros) |
| [v2.0.0](https://github.com/miguelpastenm-web/acad-estadistica-matriculas-los-rios/releases/tag/v2.0.0) | Base oficial completa (27.571 registros), preparación reproducible y conclusiones revisadas |
| [v2.0.1](https://github.com/miguelpastenm-web/acad-estadistica-matriculas-los-rios/releases/tag/v2.0.1) | Historial de versiones en el README |
| [v2.0.2](https://github.com/miguelpastenm-web/acad-estadistica-matriculas-los-rios/releases/tag/v2.0.2) | README con tecnologías, equipo y próximo paso |

## Próximo paso

Inferencia estadística sobre los mismos datos. Está planificada, todavía no implementada.

## Licencia

[MIT](LICENSE)
