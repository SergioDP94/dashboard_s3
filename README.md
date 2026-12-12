DICCIONARIO DEL CSV | Radiografía de los profesionales de datos en Latinoamérica
Pestaña de respuestas directas de Google Forms · Instituto de Analítica y Negocios

Cada fila corresponde a un envío. Se esperan 26 columnas (A–Z) porque la pregunta
de dominio genera nueve columnas. Los nombres se basan en el formulario original.
El aviso del formulario excluye la fecha de envío del CSV público. Mantén privada
la hoja original y usa una descarga local si contiene esa fecha.

1. Lectura y cambio de nombres en pandas
Copia el bloque en Python. Sustituye la ruta por tu archivo o por una URL de CSV
accesible para pandas. Si ya tienes un DataFrame, conserva el código desde nombres.

import pandas as pd

fuente = "respuestas.csv"
df = pd.read_csv(fuente, encoding="utf-8-sig")

nombres = {
    "Marca temporal": "marca_temporal",
    "¿En qué país resides actualmente?": "pais",
    "¿En qué rango de edad te encuentras?": "edad",
    "¿Cuál es el nivel de estudios más alto que has alcanzado?": "educacion",
    "¿Cuál es tu principal área de formación académica?": "formacion",
    "¿Cuál es tu situación laboral actual?": "situacion_laboral",
    "¿En qué sector económico desarrollas tu actividad principal?": "sector",
    "¿Cuántos años completos de experiencia laboral tienes?": "experiencia",
    "¿Qué relación tienen tus actividades laborales con el análisis de datos?": "relacion_datos",
    "¿Cómo calificas tu dominio de cada herramienta? [Excel]": "excel",
    "¿Cómo calificas tu dominio de cada herramienta? [Python]": "python",
    "¿Cómo calificas tu dominio de cada herramienta? [SQL]": "sql",
    "¿Cómo calificas tu dominio de cada herramienta? [Power BI]": "power_bi",
    "¿Cómo calificas tu dominio de cada herramienta? [R]": "r",
    "¿Cómo calificas tu dominio de cada herramienta? [Tableau]": "tableau",
    "¿Cómo calificas tu dominio de cada herramienta? [Looker Studio]": "looker_studio",
    "¿Cómo calificas tu dominio de cada herramienta? [Databricks]": "databricks",
    "¿Cómo calificas tu dominio de cada herramienta? [Git y GitHub]": "git",
    "¿Qué herramientas utilizas con mayor frecuencia en el trabajo o en tus estudios?": "herramientas",
    "¿Qué herramienta te interesa más aprender o fortalecer?": "herramienta_interes",
    "¿Con qué frecuencia utilizas herramientas de inteligencia artificial generativa?": "frecuencia_ia",
    "¿Qué herramientas de inteligencia artificial utilizas?": "herramientas_ia",
    "¿Para qué actividades utilizas inteligencia artificial?": "actividades_ia",
    "¿Cuántas horas semanales estimas que ahorras utilizando IA?": "horas_ahorro",
    "¿En qué medida consideras que la IA ha mejorado tu productividad?": "productividad",
    "¿Qué áreas te interesa desarrollar profesionalmente?": "intereses",
}

df.columns = df.columns.str.strip().str.replace(r"\s*\[", " [", regex=True)
df = df.rename(columns={"Timestamp": "Marca temporal", "Marca de tiempo": "Marca temporal"})
df = df.rename(columns=nombres)

# Si aparece una lista con elementos, revisa esos encabezados en el CSV.
print("Encabezados sin reconocer", [c for c in df.columns if c not in nombres.values()])

2. Valores permitidos por el formulario
La barra vertical separa opciones. Cada campo admite una sola opción, salvo los
indicados como múltiples. Las letras corresponden al orden original de la hoja.

A · marca_temporal
    Fecha y hora automáticas del envío (zona America/Lima). El formato depende de la exportación.

B · pais
    Argentina | Bolivia | Brasil | Chile | Colombia | Costa Rica | Cuba | Ecuador | El Salvador |
    España | Estados Unidos | Guatemala | Honduras | México | Nicaragua | Panamá | Paraguay | Perú |
    República Dominicana | Uruguay | Venezuela | Otro país

C · edad
    Menos de 18 años | 18 a 24 años | 25 a 29 años | 30 a 34 años | 35 a 39 años | 40 a 44 años |
    45 a 49 años | 50 años a más | Prefiero no responder

D · educacion
    Educación secundaria | Educación técnica en curso o incompleta | Educación técnica completa |
    Educación universitaria en curso o incompleta | Educación universitaria completa |
    Maestría en curso | Maestría completa | Doctorado en curso | Doctorado completo | Otro nivel

E · formacion
    Administración | Contabilidad | Economía | Estadística | Matemática | Ingeniería Industrial |
    Ingeniería de Sistemas e Informática | Ciencias de la Computación | Ciencia de Datos | Finanzas |
    Marketing | Ciencias de la Salud | Ciencias Sociales | Educación | Otras ingenierías |
    Otra área de formación | Sin formación profesional

F · situacion_laboral
    Trabajador dependiente | Trabajador independiente | Trabajador dependiente e independiente |
    Practicante | Emprendedor o empresario | Actualmente no trabajo y busco empleo |
    Actualmente no trabajo ni busco empleo

G · sector
    Banca, seguros y servicios financieros | Tecnología y telecomunicaciones | Comercio y retail |
    Educación | Salud | Minería y energía | Manufactura e industria | Transporte y logística |
    Consultoría | Construcción e inmobiliaria | Agricultura y agroindustria | Turismo y hotelería |
    Administración pública | Otro sector | Actualmente no trabajo

H · experiencia
    Años completos de experiencia laboral. Entero de 0 a 60. El 0 incluye menos de un año.

I · relacion_datos
    Es mi actividad principal | Es una actividad frecuente dentro de mis funciones |
    Es una actividad ocasional dentro de mis funciones |
    Mi trabajo no está relacionado con el análisis de datos | Actualmente no trabajo

J–R · excel, python, sql, power_bi, r, tableau, looker_studio, databricks, git
    Dominio declarado por herramienta. Enteros de 0 a 4.
    0 = Sin conocimientos | 1 = Básico | 2 = Intermedio | 3 = Avanzado | 4 = Experto

S · herramientas (múltiple)
    Excel | Python | SQL | Power BI | R | Tableau | Looker Studio | Databricks | Git y GitHub |
    Google Sheets | Stata | SPSS | SAS | Otras herramientas | Ninguna de las anteriores

T · herramienta_interes
    Excel | Python | SQL | Power BI | R | Tableau | Looker Studio | Databricks | Git y GitHub |
    Google Sheets | Otra herramienta | Ninguna por el momento

U · frecuencia_ia
    Nunca | Menos de una vez al mes | Algunas veces al mes | Una vez por semana |
    Varias veces por semana | Todos los días

V · herramientas_ia (múltiple)
    ChatGPT | Gemini | Claude | Microsoft Copilot | GitHub Copilot | DeepSeek | Perplexity | Grok |
    NotebookLM | Otras herramientas

W · actividades_ia (múltiple)
    Generación de código | Corrección de errores de programación | Análisis de datos |
    Creación de gráficos y dashboards | Automatización de procesos | Redacción de documentos |
    Búsqueda de información | Aprendizaje y formación | Generación de imágenes |
    Elaboración de presentaciones | Otras actividades

X · horas_ahorro
    Horas semanales de ahorro estimado con IA. Número de 0 a 100, admite decimales.

Y · productividad
    Mejora percibida por el uso de IA. Entero de 1 (ninguna mejora) a 10 (mejora muy significativa).

Z · intereses (múltiple, de 1 a 3)
    Análisis de datos | Business Intelligence | Ciencia de datos | Ingeniería de datos |
    Machine Learning | Deep Learning | Inteligencia artificial generativa |
    Automatización de procesos | Forecasting y series de tiempo | Estadística aplicada |
    Visualización de datos y dashboards | Análisis geoespacial | Big Data | Cloud Computing |
    Desarrollo de aplicaciones | Otras áreas

3. Reglas para analizar las respuestas
• Si frecuencia_ia es "Nunca", los cuatro campos V–Y quedan vacíos por diseño.
  Conserva esos vacíos. Un 0 en horas_ahorro significa que la persona usa IA y
  declara que no ahorra tiempo.
• Solo en las columnas múltiples, separa las selecciones después de leer el CSV.
  Ejemplo de conteo por herramienta en pandas.
  df["herramientas"].dropna().str.split(", ").explode().value_counts()
• "Banca, seguros y servicios financieros" es un único sector. Conserva la coma.
• Si se marca "Ninguna de las anteriores" en herramientas, debe ir sola.
