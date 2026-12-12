import pandas as pd
import plotly.express as px
import streamlit as st

# Configuración inicial de la página
st.set_page_config(
    page_title="Radiografía de Datos LATAM",
    page_icon="📊",
    layout="wide",
)

px.defaults.template = "plotly_white"
AZUL = "#24549C"
VERDE = "#007F77"

URL_CSV = "https://docs.google.com/spreadsheets/d/e/2PACX-1vTwe9m8J3s4ss--9AlgWhnzEn3O0lIwn9zNVovPJVYJUFWilgwKu2rmUdxzIMSEMqALW1exzviq07QR/pub?gid=202202141&single=true&output=csv"

NOMBRES = {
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

NIVELES = {
    "excel": "Excel",
    "python": "Python",
    "sql": "SQL",
    "power_bi": "Power BI",
    "r": "R",
    "tableau": "Tableau",
    "looker_studio": "Looker Studio",
    "databricks": "Databricks",
    "git": "Git y GitHub",
}


@st.cache_data(ttl=300)
def cargar_datos() -> pd.DataFrame:
    preguntas = [titulo for titulo in NOMBRES if titulo != "Timestamp"]
    respuestas = pd.read_csv(URL_CSV, usecols=preguntas, encoding="utf-8-sig")
    df = respuestas.rename(columns=NOMBRES)

    numericas = ["experiencia", "horas_ahorro", "productividad"] + list(NIVELES)
    for columna in numericas:
        df[columna] = pd.to_numeric(df[columna], errors="coerce")

    return df


# Carga de datos
df = cargar_datos()

# --- BARRA LATERAL (FILTROS Y ACTUALIZACIÓN) ---
st.sidebar.header("Filtros del Dashboard")

paises_disponibles = ["Todos"] + sorted(df["pais"].dropna().unique().tolist())
pais_elegido = st.sidebar.selectbox("País de residencia", paises_disponibles)

if st.sidebar.button("🔄 Actualizar datos desde Sheets"):
    st.cache_data.clear()
    st.rerun()

# Filtrar grupo de estudio
if pais_elegido != "Todos":
    grupo = df[df["pais"] == pais_elegido].copy()
else:
    grupo = df.copy()

# --- ENCABEZADO Y MÉTRICAS CLAVE (KPIs) ---
st.title("📊 ¿Qué herramientas usa el grupo y cuáles quiere aprender?")
st.caption(f"Radiografía de los profesionales de datos en Latinoamérica · Filtro activo: **{pais_elegido}**")

if grupo.empty:
    st.warning("Sin respuestas para graficar con el filtro seleccionado.")
    st.stop()

frecuencia = grupo["frecuencia_ia"].dropna()
usuarios_ia = grupo[grupo["frecuencia_ia"].notna() & (grupo["frecuencia_ia"] != "Nunca")]

col1, col2, col3, col4 = st.columns(4)
col1.metric("Envíos seleccionados", len(grupo))
col2.metric(
    "Usan IA generativa",
    f"{len(usuarios_ia) / len(frecuencia):.1%}" if len(frecuencia) > 0 else "N/D",
    f"{len(usuarios_ia)} de {len(frecuencia)} resp.",
)
col3.metric(
    "Mediana experiencia",
    f"{grupo['experiencia'].median():g} años" if grupo["experiencia"].count() > 0 else "N/D",
)
col4.metric(
    "Mediana ahorro IA",
    f"{usuarios_ia['horas_ahorro'].median():g} h/sem" if usuarios_ia["horas_ahorro"].count() > 0 else "N/D",
)

st.divider()

# --- PESTAÑAS PARA ORGANIZAR LAS VISUALIZACIONES ---
tab1, tab2, tab3, tab4 = st.tabs([
    "1. Perfil del Grupo",
    "2. Herramientas: Dominio, Uso e Interés",
    "3. Inteligencia Artificial",
    "4. Áreas de Interés y Datos",
])

# ==================== TAB 1: PERFIL DEL GRUPO ====================
with tab1:
    c1, c2 = st.columns(2)

    with c1:
        titulos_perfil = {
            "pais": "país de residencia",
            "formacion": "área de formación",
            "sector": "sector económico",
        }
        var_perfil = st.selectbox(
            "Variable demográfica/laboral a explorar:",
            options=list(titulos_perfil.keys()),
            format_func=lambda k: titulos_perfil[k].capitalize(),
        )

        conteo = grupo[var_perfil].value_counts().sort_values()
        tabla_perfil = conteo.rename_axis("categoria").reset_index(name="envios")

        if not tabla_perfil.empty:
            fig_perfil = px.bar(
                tabla_perfil,
                x="envios",
                y="categoria",
                orientation="h",
                text="envios",
                title="Respuestas por " + titulos_perfil[var_perfil],
                labels={"envios": "Envíos", "categoria": ""},
                color_discrete_sequence=[AZUL],
                height=max(350, 120 + 34 * len(tabla_perfil)),
            )
            fig_perfil.update_yaxes(type="category")
            st.plotly_chart(fig_perfil, use_container_width=True)

    with c2:
        st.write("")  # Espaciado para alinear con el selectbox izquierdo
        st.write("")
        if grupo["experiencia"].count() > 0:
            fig_exp = px.histogram(
                grupo,
                x="experiencia",
                color_discrete_sequence=[VERDE],
                title="Experiencia laboral en intervalos de cinco años",
                labels={"experiencia": "Años completos"},
                height=420,
            )
            fig_exp.update_traces(xbins=dict(start=0, end=65, size=5))
            fig_exp.update_layout(bargap=0.08, yaxis_title="Envíos")
            st.plotly_chart(fig_exp, use_container_width=True)

# ==================== TAB 2: HERRAMIENTAS ====================
with tab2:
    # Mapa de calor de dominio
    distribucion = {
        etiqueta: grupo[col].value_counts().reindex(range(5), fill_value=0)
        for col, etiqueta in NIVELES.items()
    }
    matriz = pd.DataFrame(distribucion).T
    matriz.columns = [
        "0 · Sin conocimientos",
        "1 · Básico",
        "2 · Intermedio",
        "3 · Avanzado",
        "4 · Experto",
    ]

    fig_heatmap = px.imshow(
        matriz,
        text_auto=True,
        aspect="auto",
        color_continuous_scale="Blues",
        zmin=0,
        title="Dominio declarado por herramienta (Autoevaluación)",
        labels={"x": "Nivel", "y": "", "color": "Envíos"},
        height=460,
    )
    fig_heatmap.update_xaxes(side="bottom")
    st.plotly_chart(fig_heatmap, use_container_width=True)

    st.divider()
    col_uso, col_interes = st.columns(2)

    with col_uso:
        opciones = grupo["herramientas"].dropna().astype(str).str.split(", ")
        menciones = opciones.explode().str.strip()
        uso = menciones.value_counts().sort_values().rename_axis("opcion").reset_index(name="menciones")

        if not uso.empty:
            uso["porcentaje"] = 100 * uso["menciones"] / len(opciones)
            fig_uso = px.bar(
                uso,
                x="porcentaje",
                y="opcion",
                orientation="h",
                text="porcentaje",
                hover_data=["menciones"],
                range_x=[0, 115],
                color_discrete_sequence=[VERDE],
                title=f"Uso frecuente · {len(opciones)} respuestas (Selección múltiple)",
                labels={"porcentaje": "% de respuestas", "opcion": "", "menciones": "Menciones"},
                height=max(360, 140 + 32 * len(uso)),
            )
            fig_uso.update_traces(texttemplate="%{text:.1f}%", textposition="outside")
            fig_uso.update_xaxes(ticksuffix="%")
            st.plotly_chart(fig_uso, use_container_width=True)

    with col_interes:
        preferencias = grupo["herramienta_interes"].value_counts().sort_values()
        preferencias = preferencias.rename_axis("herramienta").reset_index(name="envios")

        if not preferencias.empty:
            fig_int = px.bar(
                preferencias,
                x="envios",
                y="herramienta",
                orientation="h",
                text="envios",
                title="Herramienta que más interesa aprender o fortalecer",
                labels={"envios": "Envíos", "herramienta": ""},
                color_discrete_sequence=[AZUL],
                height=max(360, 130 + 33 * len(preferencias)),
            )
            st.plotly_chart(fig_int, use_container_width=True)

# ==================== TAB 3: INTELIGENCIA ARTIFICIAL ====================
with tab3:
    col_ia1, col_ia2 = st.columns(2)

    with col_ia1:
        orden_ia = [
            "Nunca",
            "Menos de una vez al mes",
            "Algunas veces al mes",
            "Una vez por semana",
            "Varias veces por semana",
            "Todos los días",
        ]
        if not frecuencia.empty:
            conteo_ia = frecuencia.value_counts().reindex(orden_ia, fill_value=0)
            tabla_ia = conteo_ia.rename_axis("frecuencia").reset_index(name="envios")
            fig_frec = px.bar(
                tabla_ia,
                x="frecuencia",
                y="envios",
                text="envios",
                title="Frecuencia de uso de IA generativa",
                color_discrete_sequence=[AZUL],
                labels={"frecuencia": "", "envios": "Envíos"},
                height=430,
            )
            fig_frec.update_xaxes(tickangle=-25)
            st.plotly_chart(fig_frec, use_container_width=True)

    with col_ia2:
        pares = usuarios_ia[["horas_ahorro", "productividad"]].dropna()
        puntos = pares.groupby(["horas_ahorro", "productividad"]).size().reset_index(name="envios")

        if puntos.empty:
            st.info("Aún no hay respuestas con horas de ahorro y productividad para este grupo.")
        else:
            fig_scatter = px.scatter(
                puntos,
                x="horas_ahorro",
                y="productividad",
                size="envios",
                size_max=27,
                title=f"Ahorro y mejora percibida · {len(pares)} usuarios activos de IA",
                labels={
                    "horas_ahorro": "Horas ahorradas por semana",
                    "productividad": "Mejora percibida (1 a 10)",
                    "envios": "Envíos",
                },
                color_discrete_sequence=[VERDE],
                height=430,
            )
            fig_scatter.update_yaxes(range=[0.5, 10.5], dtick=1)
            fig_scatter.update_xaxes(rangemode="tozero")
            st.plotly_chart(fig_scatter, use_container_width=True)

# ==================== TAB 4: ÁREAS DE INTERÉS Y TABLA ====================
with tab4:
    opciones_mult = {
        "intereses": "Áreas profesionales con más menciones (Top 10)",
        "actividades_ia": "Actividades en las que utilizan IA (Top 10)",
        "herramientas_ia": "Herramientas de IA más utilizadas (Top 10)",
    }
    var_mult = st.selectbox(
        "Selecciona la pregunta de selección múltiple a rankear:",
        options=list(opciones_mult.keys()),
        format_func=lambda k: opciones_mult[k],
    )

    areas = grupo[var_mult].dropna().astype(str).str.split(", ").explode().str.strip()
    ranking = areas.value_counts().head(10).sort_values()
    ranking = ranking.rename_axis("categoria").reset_index(name="menciones")

    if not ranking.empty:
        fig_rank = px.bar(
            ranking,
            x="menciones",
            y="categoria",
            orientation="h",
            text="menciones",
            title=opciones_mult[var_mult],
            labels={"categoria": "", "menciones": "Menciones"},
            color_discrete_sequence=[AZUL],
            height=max(350, 140 + 35 * len(ranking)),
        )
        st.plotly_chart(fig_rank, use_container_width=True)

    with st.expander("Ver tabla de registros filtrados"):
        st.dataframe(grupo, use_container_width=True)