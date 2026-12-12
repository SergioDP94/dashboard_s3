# Encuesta sobre herramientas de datos e inteligencia artificial

**Dashboard con Python · Sesión 3**  
Instituto de Analítica y Negocios

¿Qué herramientas usamos con más frecuencia y cuáles queremos aprender? En esta clase analizamos las respuestas de Google Forms con pandas y construimos gráficos interactivos con Plotly.

**[Abrir el cuaderno de clase](Encuesta_con_pandas_y_Plotly.ipynb)** · [Consultar las preguntas](#preguntas-y-valores) · [Ver el código de Python](#lectura-del-csv-con-pandas)

## Estructura del CSV

Cada fila representa un envío. Las 17 preguntas generan 25 variables porque la cuadrícula de dominio aporta nueve columnas. La hoja original también incluye la hora de envío.

| Columnas | Contenido | Uso en el análisis |
| :--- | :--- | :--- |
| A | Marca temporal | Se omite en la lectura |
| B–E | País, edad, estudios y formación | Describir al grupo |
| F–I | Empleo, sector, experiencia y relación con datos | Comparar perfiles laborales |
| J–R | Dominio de nueve herramientas | Comparar los niveles del 0 al 4 |
| S–T | Uso frecuente y herramienta de interés | Distinguir el uso actual del interés por aprender |
| U–Y | Frecuencia de uso de IA y experiencia declarada | Medir el uso y resumir la percepción de ahorro |
| Z | Intereses profesionales | Contar hasta tres menciones por envío |

## Preguntas y valores

Despliega cada bloque para consultar las categorías exactas. Las letras corresponden al orden de la hoja original.

<details>
<summary><strong>1. Perfil general</strong></summary>

| Columna y variable | Pregunta y valores admitidos |
| :--- | :--- |
| A · `marca_temporal` | **Fecha de envío**<br>Fecha y hora de envío en Lima. Se excluye del análisis. |
| B · `pais` | **¿En qué país resides actualmente?**<br>Argentina · Bolivia · Brasil · Chile · Colombia · Costa Rica · Cuba · Ecuador · El Salvador · España · Estados Unidos · Guatemala · Honduras · México · Nicaragua · Panamá · Paraguay · Perú · República Dominicana · Uruguay · Venezuela · Otro país |
| C · `edad` | **¿En qué rango de edad te encuentras?**<br>Menos de 18 años · 18 a 24 años · 25 a 29 años · 30 a 34 años · 35 a 39 años · 40 a 44 años · 45 a 49 años · 50 años a más · Prefiero no responder |
| D · `educacion` | **¿Cuál es el nivel de estudios más alto que has alcanzado?**<br>Educación secundaria · Educación técnica en curso o incompleta · Educación técnica completa · Educación universitaria en curso o incompleta · Educación universitaria completa · Maestría en curso · Maestría completa · Doctorado en curso · Doctorado completo · Otro nivel |
| E · `formacion` | **¿Cuál es tu principal área de formación académica?**<br>Administración · Contabilidad · Economía · Estadística · Matemática · Ingeniería Industrial · Ingeniería de Sistemas e Informática · Ciencias de la Computación · Ciencia de Datos · Finanzas · Marketing · Ciencias de la Salud · Ciencias Sociales · Educación · Otras ingenierías · Otra área de formación · Sin formación profesional |

</details>

<details>
<summary><strong>2. Trayectoria laboral</strong></summary>

| Columna y variable | Pregunta y valores admitidos |
| :--- | :--- |
| F · `situacion_laboral` | **¿Cuál es tu situación laboral actual?**<br>Trabajador dependiente · Trabajador independiente · Trabajador dependiente e independiente · Practicante · Emprendedor o empresario · Actualmente no trabajo y busco empleo · Actualmente no trabajo ni busco empleo |
| G · `sector` | **¿En qué sector económico desarrollas tu actividad principal?**<br>Banca, seguros y servicios financieros · Tecnología y telecomunicaciones · Comercio y retail · Educación · Salud · Minería y energía · Manufactura e industria · Transporte y logística · Consultoría · Construcción e inmobiliaria · Agricultura y agroindustria · Turismo y hotelería · Administración pública · Otro sector · Actualmente no trabajo |
| H · `experiencia` | **¿Cuántos años completos de experiencia laboral tienes?**<br>Años completos, de **0 a 60**. El 0 incluye menos de un año de experiencia. |
| I · `relacion_datos` | **¿Qué relación tienen tus actividades laborales con el análisis de datos?**<br>Es mi actividad principal · Es una actividad frecuente dentro de mis funciones · Es una actividad ocasional dentro de mis funciones · Mi trabajo no está relacionado con el análisis de datos · Actualmente no trabajo |

</details>

<details>
<summary><strong>3. Dominio, uso e interés por herramientas</strong></summary>

**¿Cómo calificas tu dominio de cada herramienta?** La cuadrícula genera una columna por herramienta. Cada participante elige un nivel en cada fila.

| Valor | 0 | 1 | 2 | 3 | 4 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Nivel | Sin conocimientos | Básico | Intermedio | Avanzado | Experto |

| Columna | Herramienta | Variable |
| :--- | :--- | :--- |
| J | Excel | `excel` |
| K | Python | `python` |
| L | SQL | `sql` |
| M | Power BI | `power_bi` |
| N | R | `r` |
| O | Tableau | `tableau` |
| P | Looker Studio | `looker_studio` |
| Q | Databricks | `databricks` |
| R | Git y GitHub | `git` |

| Columna y variable | Pregunta y valores admitidos |
| :--- | :--- |
| S · `herramientas` | **¿Qué herramientas utilizas con mayor frecuencia en el trabajo o en tus estudios?**<br>**Selección múltiple.** Si eliges «Ninguna de las anteriores», márcala sola. Excel · Python · SQL · Power BI · R · Tableau · Looker Studio · Databricks · Git y GitHub · Google Sheets · Stata · SPSS · SAS · Otras herramientas · Ninguna de las anteriores |
| T · `herramienta_interes` | **¿Qué herramienta te interesa más aprender o fortalecer?**<br>Excel · Python · SQL · Power BI · R · Tableau · Looker Studio · Databricks · Git y GitHub · Google Sheets · Otra herramienta · Ninguna por el momento |

</details>

<details>
<summary><strong>4. Inteligencia artificial</strong></summary>

Quienes eligen **Nunca** en `frecuencia_ia` pasan directamente a la pregunta de intereses. Por eso quedan vacías las columnas V a Y. Conserva esos vacíos para distinguirlos de una respuesta igual a cero.

| Columna y variable | Pregunta y valores admitidos |
| :--- | :--- |
| U · `frecuencia_ia` | **¿Con qué frecuencia utilizas herramientas de inteligencia artificial generativa?**<br>Nunca · Menos de una vez al mes · Algunas veces al mes · Una vez por semana · Varias veces por semana · Todos los días |
| V · `herramientas_ia` | **¿Qué herramientas de inteligencia artificial utilizas?**<br>**Selección múltiple.** ChatGPT · Gemini · Claude · Microsoft Copilot · GitHub Copilot · DeepSeek · Perplexity · Grok · NotebookLM · Otras herramientas |
| W · `actividades_ia` | **¿Para qué actividades utilizas inteligencia artificial?**<br>**Selección múltiple.** Generación de código · Corrección de errores de programación · Análisis de datos · Creación de gráficos y dashboards · Automatización de procesos · Redacción de documentos · Búsqueda de información · Aprendizaje y formación · Generación de imágenes · Elaboración de presentaciones · Otras actividades |
| X · `horas_ahorro` | **¿Cuántas horas semanales estimas que ahorras utilizando IA?**<br>Horas por semana, de **0 a 100**. Admite decimales. El 0 indica que la persona usa IA y declara que no ahorra tiempo. |
| Y · `productividad` | **¿En qué medida consideras que la IA ha mejorado tu productividad?**<br>Entero de **1 a 10**. El 1 indica ninguna mejora y el 10, una mejora muy significativa. |

</details>

<details>
<summary><strong>5. Intereses profesionales</strong></summary>

| Columna y variable | Pregunta y valores admitidos |
| :--- | :--- |
| Z · `intereses` | **¿Qué áreas te interesa desarrollar profesionalmente?**<br>**Elige de una a tres opciones.** Análisis de datos · Business Intelligence · Ciencia de datos · Ingeniería de datos · Machine Learning · Deep Learning · Inteligencia artificial generativa · Automatización de procesos · Forecasting y series de tiempo · Estadística aplicada · Visualización de datos y dashboards · Análisis geoespacial · Big Data · Cloud Computing · Desarrollo de aplicaciones · Otras áreas |

</details>

## Lectura del CSV con pandas

Copia los siguientes bloques en orden. Puedes usar una descarga local llamada `respuestas.csv` o asignar a `fuente` la variable `url_csv` del cuaderno.

### 1. Preparar la fuente y el diccionario

```python
import pandas as pd

fuente = "respuestas.csv"

nombres = {
    "Timestamp": "marca_temporal",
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
```

### 2. Leer y renombrar las respuestas

Seleccionamos las 25 columnas por el texto de las preguntas. Así, el orden de las columnas puede cambiar y la lectura funciona aunque la fuente omita `Timestamp`. Si editas una pregunta en el formulario, revisa también su encabezado en el diccionario.

```python
preguntas = [titulo for titulo in nombres if titulo != "Timestamp"]
respuestas = pd.read_csv(fuente, usecols=preguntas, encoding="utf-8-sig")
df = respuestas.rename(columns=nombres)
print(f"{len(df)} respuestas y {len(df.columns)} variables de análisis")
```

### 3. Contar selecciones múltiples

Una respuesta como `Excel, SQL` aporta una mención a cada herramienta. Primero separamos las opciones y después contamos cuántas veces aparece cada una.

```python
selecciones = df["herramientas"].dropna().str.split(", ").explode()
print(selecciones.value_counts())
```

Aplica esta transformación solo a `herramientas`, `herramientas_ia`, `actividades_ia` e `intereses`. En `sector`, «Banca, seguros y servicios financieros» es una sola categoría.

## Actualizar los gráficos

Vuelve a ejecutar el cuaderno desde la lectura del CSV. El total de envíos permite comprobar si la versión publicada ya incluye las respuestas nuevas. Cada gráfico describe al grupo que respondió la encuesta.

> **Privacidad.** La encuesta indica que se publicarán respuestas sin fecha de envío. Excluye la marca temporal antes de publicar los datos. Omitirla en pandas solo cambia lo que se carga en el cuaderno.
