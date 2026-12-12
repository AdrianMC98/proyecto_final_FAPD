 Análisis de Siniestralidad Ferroviaria en España (2010–2024)
Proyecto integrador de análisis, limpieza y preprocesamiento de datos sobre accidentes ferroviarios en la red española. El estudio combina registros históricos oficiales de la Comisión de Investigación de Accidentes Ferroviarios (CIAF) con circulaciones normales simuladas para demostrar técnicas avanzadas de filtrado, Feature Engineering, Análisis Exploratorio de Datos (EDA) y contraste estadístico de hipótesis.
 Objetivos e Hipótesis de Investigación
El proyecto busca responder a dos preguntas fundamentales sobre la seguridad operativa en el transporte ferroviario español:
Hipótesis Principal (Frecuencia de Causas): ¿Existen más accidentes ferroviarios en España provocados por fallos en los sistemas o por fallos humanos?
Hipótesis Secundaria (Severidad y Letalidad): ¿Qué categoría de causa y qué tipología de accidente concentran mayor número de víctimas (fallecidos y heridos)?
 Descripción del Dataset (Dataset_Trenes_España.csv)
El conjunto de datos consta de 10.000 registros y 32 variables que abarcan el periodo 2010–2024:
Accidentes (n = 97, 0,97%): Registros reales extraídos de los informes técnicos de la CIAF, con información detallada sobre lugar, línea, operadora, material rodante, velocidad, víctimas y clasificación de causa (fallos en los sistemas vs. fallo humano).
Buenos viajes (n = 9.903, 99,03%): Registros sintéticos coherentes con las líneas, operadoras (Renfe, Adif, Iryo, Ouigo, Feve/RAM) y horarios de la red española, creados para reflejar el desbalanceo real de clases y aplicar técnicas de segmentación y filtrado booleano en pandas.
 Estructura del Repositorio
├── data/
│   ├── Dataset1 - Accidentes (ampliado 2010-2013).xlsx  # Dataset original (97 accidentes CIAF)
│   └── Dataset_Trenes_España.csv                        # Dataset expandido (10.000 registros)
├── figuras/
│   ├── 01_diagnostico_outliers.png                      # Boxplots IQR de velocidad, fallecidos y heridos
│   ├── 02_eda_univariante_causas.png                  # Distribución por categoría y subcategoría
│   ├── 03_eda_univariante_numericas.png               # Histogramas y KDE de velocidad y antigüedad
│   ├── 04_eda_bivariante_causa_severidad.png            # Heatmap y víctimas acumuladas por tipología
│   ├── 05_evolucion_anual_causas.png                    # Serie temporal anual (2010–2024)
│   └── 06_contraste_hipotesis_victimas.png              # Proporciones de accidentes con víctimas
├── notebooks/
│   └── Analisis_Siniestralidad_Ferroviaria.ipynb        # Notebook principal documentado por fases
├── scripts/
│   └── generar_dataset.py                               # Script de generación de datos sintéticos
├── Informe_Tecnico_Siniestralidad.pdf                   # Exportación ejecutiva del análisis
├── Presentacion_Siniestralidad.pptx                   # Deck visual para defensa del proyecto
└── README.md

 Metodología del Proyecto
El flujo de trabajo en el Jupyter Notebook está estructurado en 5 fases:
Fase 1: Introducción y Diagnóstico Inicial
Carga de datos y auditoría de dimensiones (10.000 × 32).
Clasificación conceptual de variables (numéricas continuas, numéricas discretas, temporales y categóricas).
Segmentación inicial entre Accidentes y Buenos viajes.
Fase 2: Limpieza de Datos y Feature Engineering
Control de duplicados y nulos: Verificación de registros duplicados e imputación fundamentada según el tipo de servicio (ej. Viajeros a bordo = 0 en trenes de mercancías e imputación por mediana condicionada para velocidades faltantes).
Gestión ética y técnica de Outliers: Detección mediante el criterio del Rango Intercuartílico ($\text{IQR}$). Se etiquetan explícitamente mediante banderas binarias (Outlier_Velocidad, Outlier_Fallecidos, Outlier_Heridos) sin eliminarlos, al tratarse de eventos críticos reales (como el accidente de Angrois en 2013 o colisiones urbanas en Cercanías/Rodalies).
Feature Engineering:
Extracción de Año, Mes, Dia_Semana y Franja_Horaria (Madrugada, Mañana, Tarde, Noche).
Macro-agrupación de tipologías de accidente (Descarrilamiento, Arrollamiento, Colisión, Rebase de señal, Otros).
Normalización de operadoras ferroviarias y cálculo de Diferencia_Velocidad, Exceso_Velocidad, Total_Victimas y Gravedad.
Fase 3: Análisis Exploratorio de Datos (EDA)
Univariante: Análisis de frecuencias, tendencia central (media vs. mediana) y asimetría (skewness) en variables numéricas y categóricas.
Bivariante y Multivariante: Tablas de contingencia, mapas de calor (heatmaps) entre tipología y causa, evolución temporal (2010–2024) y análisis de sensibilidad comparando métricas con y sin valores extremos.
Fase 4: Contraste Estadístico de Hipótesis (=0.05)
Bondad de ajuste (2 y Prueba Binomial): Evaluación del reparto de frecuencias entre fallos de sistema (56) y fallos humanos (41).
Independencia (2): Evaluación de la asociación entre la categoría de causa y la existencia de víctimas (Hubo_Victimas).
Normalidad y Prueba No Paramétrica: Comprobación de no normalidad mediante Shapiro-Wilk (p<0.001) y aplicación del test Mann-Whitney U para comparar la magnitud de víctimas entre ambas causas.
Fase 5: Conclusiones y Limitaciones
Síntesis de hallazgos accionables, recomendaciones de seguridad operativa y documentación de limitaciones de la fuente.
 Principales Resultados
Contraste Evaluado
Prueba Aplicada
Estadístico
p-valor
Conclusión (=0.05)
Frecuencia: Sistemas (57,7%) vs. Humano (42,3%)
2 Bondad de Ajuste
2=2.32
0.1278
No se rechaza H0 (Frecuencia estadísticamente equilibrada)
Asociación: Causa vs. Accidentes con Víctimas
2 de Independencia
2=7.83
0.0051
Se rechaza H0 (61,0% con víctimas en fallo humano vs. 30,4% en sistemas)
Severidad: Total de Víctimas por Causa
Mann-Whitney U
U=1512.0
0.0033
Se rechaza H0 (Mayor letalidad y volumen de víctimas en fallo humano)

Insights Clave
Frecuencia vs. Letalidad: Aunque los fallos en los sistemas generan más incidentes (56 frente a 41, liderados por descarrilamientos técnicos), los fallos humanos concentran el 91,2% de los fallecidos (104 frente a 10). Incluso excluyendo el caso extremo de Angrois (80 fallecidos), la mortalidad por fallo humano sigue duplicando a la de fallos técnicos (24 frente a 10).
Perfiles de Riesgo Diferenciados: Los arrollamientos presentan la mayor tasa de letalidad relativa (mortales en el 75,0% de los casos), mientras que las colisiones urbanas en Cercanías/Rodalies ocurren a baja velocidad pero generan outliers elevados de heridos por la alta densidad de pasajeros.


 Instalación y Ejecución
Clonar el repositorio:
git clone https://github.com/tu-usuario/tu-repositorio.git
cd tu-repositorio

Instalar dependencias:
pip install pandas numpy matplotlib seaborn scipy openpyxl jupyter

Ejecutar el análisis: Abre notebooks/Analisis_Siniestralidad_Ferroviaria.ipynb en Jupyter Notebook o VS Code y selecciona Restart & Run All. Todos los gráficos se exportarán automáticamente en alta resolución (300 dpi) dentro de la carpeta figuras/.


 Limitaciones del Estudio
Sesgo de cobertura: Los 97 accidentes corresponden exclusivamente a sucesos graves investigados formalmente por la CIAF.
Clase mayoritaria sintética: Los 9.903 registros de operación normal son simulados con fines metodológicos de preprocesamiento y balanceo; las inferencias estadísticas se calcularon exclusivamente sobre los 97 casos históricos.

*(Recuerda actualizar únicamente las rutas de carpetas y el enlace `git clone` con la URL exacta de tu repositorio en GitHub si tienes los archivos en la raíz en lugar de subcarpetas).*


