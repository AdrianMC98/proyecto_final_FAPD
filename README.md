# Análisis de siniestralidad ferroviaria en España (2010-2024)

Proyecto de Fundamentos de Análisis y Procesamiento de Datos (FAPD) sobre siniestralidad ferroviaria en España. El análisis combina registros reales de accidentes con viajes sin incidentes generados de forma sintética para estudiar la frecuencia de accidentes, sus causas, las víctimas y la posible relación con variables técnicas y operativas.

El periodo analizado es 2010-2024 y el conjunto final contiene **194 registros**:

- 97 accidentes reales de trenes.
- 97 viajes sin incidentes simulados como grupo de comparación.

## Integrantes

Adrián Muñoz Chaves

Cristopher Rafael Alarcón Muñoz

Gabriel Moreno Senaha

Regina Coello Coello

## Objetivos

- Limpiar y documentar los datos ferroviarios.
- Generar variables derivadas relevantes para el análisis.
- Detectar valores atípicos sin eliminarlos de forma automática.
- Explorar patrones por causa, compañía, estacionalidad, velocidad, antigüedad y fabricante.
- Contrastar las hipótesis planteadas mediante pruebas estadísticas.
- Presentar los resultados mediante tablas y gráficos exportados.

## Contenido del análisis

El notebook principal desarrolla el estudio en cinco fases:

1. **Introducción y diagnóstico inicial**: contexto, descripción de fuentes y preguntas de negocio.
2. **Limpieza y feature engineering**: tipos de datos, valores nulos, duplicados, variable objetivo y variables derivadas.
3. **Análisis exploratorio**: distribución de causas y víctimas, estacionalidad, compañías, velocidad, antigüedad y fabricantes.
4. **Contraste estadístico**: pruebas de asociación, normalidad y comparación de grupos.
5. **Conclusiones**: respuestas a las hipótesis, hallazgos principales y limitaciones del estudio.

Las pruebas empleadas incluyen contraste de frecuencias, tablas de contingencia, Shapiro-Wilk y Mann-Whitney U, además de la correlación de Spearman.

## Estructura del repositorio

```text
proyecto_final_FAPD/
|
|-- README.md
|-- Generador_trenes.py
|-- Proyecto_fapd_trenes_espana.ipynb
|-- requirements.txt
|
|-- data/
|   |-- raw/
|   |   |-- Accidentes_de_trenes_actualizado.xlsx
|   |   |-- Dataset_Trenes_Espana.csv
|   |   `-- Dataset_Trenes_Espana.xlsx
|   `-- clean/
|       |-- Dataset_Accidentes_Limpio.csv
|       |-- Dataset_Accidentes_Limpio.parquet
|       |-- Dataset_Trenes_España_Limpio.csv
|       `-- Dataset_Trenes_España_Limpio.parquet
|
|-- images/
|   |-- 01_diagnostico_outliers.png
|   |-- 02_eda_causas_totales_vs_mortales.png
|   |-- 03_eda_estacionalidad_y_companias.png
|   |-- 03b_eda_fallecidos_vs_velocidad.png
|   |-- 04_eda_velocidad_y_fabricantes.png
|   |-- 05_eda_antiguedad_y_operadores.png
|   |-- 05b_eda_antiguedad_zoom20.png
|   |-- 06_eda_evolucion_y_correlaciones.png
|   `-- 07_contraste_hipotesis_completo.png
|
`-- docs/
    |-- limpieza_datos_trenes.html
    `-- limpieza_datos_trenes.pdf
```

### Descripción de los directorios

- `data/raw/`: fuentes originales y dataset combinado antes de la limpieza.
- `data/clean/`: datasets finales limpios en formatos CSV y Parquet.
- `images/`: figuras utilizadas en el informe y la presentación.
- `docs/`: versiones HTML y PDF del documento asociado a la limpieza de datos.
- `Generador_trenes.py`: script que combina los accidentes reales con 97 viajes sintéticos y genera los archivos completos en `data/raw/`.
- `Proyecto_fapd_trenes_espana.ipynb`: notebook principal con la limpieza, el EDA y los contrastes estadísticos.

## Requisitos

El proyecto utiliza Python y las principales bibliotecas incluidas en `requirements.txt`, entre ellas pandas, NumPy, Matplotlib, Seaborn, SciPy y Jupyter.

Ejemplo de instalación en Windows:


py -m venv .venv

.venv\Scripts\Activate.ps1

python -m pip install -r requirements.txt

## Ejecución

Para reproducir el análisis completo:

jupyter notebook Proyecto_fapd_trenes_espana.ipynb

Para regenerar el dataset combinado de 194 registros:

python Generador_trenes.py

## Limitaciones

- El conjunto sintético representa buenos viajes y no accidentes adicionales.
- Las variables simuladas están pensadas para permitir comparaciones y no deben interpretarse como observaciones reales.
- La cantidad de accidentes reales es reducida, por lo que los resultados deben interpretarse con cautela.
