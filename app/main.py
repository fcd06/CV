import pandas as pd
import plotly.graph_objects as go 
import streamlit as st

st.set_page_config(page_title="Darío y Fabián | Ciencia de Datos", layout="wide")

# 1. DATOS

DARIO: str = "Darío"
FABIAN: str = "Fabián"

COLOR: dict[str,str] = {
    "fondo": "#000A30",
    "panel": "#06194A",
    "texto": "#F2F6F7",
    "tenue": "#8FA3B8",
    DARIO: "#4ECDC4",   
    FABIAN: "#F4A261",
}

PASATIEMPOS: dict[str,str] = {
    DARIO: "Encuentra su equilibrio en la guitarra y en la estrategia de coleccionar cartas de Yu-Gi-Oh.",
    FABIAN: "Desconecta leyendo sobre deportes o armando su cubo de Rubik.",
}



HABILIDADES: dict[str, dict[str, int]] = {
    DARIO: {
            "Programación(Python)": 5,
            "Estadística/Matemática": 4,
            "SQL": 3,
    },
    FABIAN: {
        "Programación(Python)": 3,
        "Estadística/Matemática": 5,
        "SQL": 5,
    },
}


NOTAS: pd.DataFrame = pd.DataFrame(
    [
        ("Lógica", "Razonar", 3, 4),
        ("Álgebra Lineal", "Razonar", 4, 5),
        ("Análisis Matemático I", "Razonar", 4, 4),
        ("Análisis Matemático II", "Razonar", 4, 5),
        ("Filosofía", "Razonar", 4, 4),
        ("Programación I", "Calcular", 4, 5),
        ("Matemática Numérica", "Calcular", 5, 5),
        ("Intro. a Ciencia de Datos", "Interpretar", 4, 4),
        ("Análisis Exploratorio de Datos", "Interpretar", 5, 5),
    ],
    columns=["asignatura", "capa", DARIO, FABIAN],
)

OBJETIVOS_PRIMER_ANIO: list[str] = [
    "Aplicamos lo aprendido a problemas diseñados para integrar varias asignaturas con la ciencia de datos.",
    "Desarrollamos abstracción y razonamiento matemático-computacional: lógica, álgebra, geometría y análisis.",
    "Programamos algoritmos que responden preguntas simples sobre un dominio de datos concreto.",
    "Describimos estadísticamente los datos para hacer su análisis exploratorio.",
    "Consultamos literatura en español e inglés y elaboramos esquemas y resúmenes.",
    "Creamos productos comunicativos con narrativa a partir de nuestros resultados (esta pieza es uno).",
    "Adquirimos los fundamentos filosóficos de la concepción científica del mundo.",
    "Dimos los primeros pasos en la captura, preprocesamiento y exploración de datos reales.",
]

PROYECTOS: list[dict[str, str]] = [
    {
        "nombre": "Análisis exploratorio de proyectos de software",
        "tipo": "Análisis Exploratorio de Datos",
        "descripcion": (
            "Exploramos datos de proyectos de software para buscar qué se asocia con la "
            "cantidad de errores. Hallazgo: la experiencia del equipo no garantiza menos errores."
        ),
    },
    {
        "nombre": "AquaLife",
        "tipo": "Bases de Datos",
        "descripcion": (
            "Diseñamos una base de datos relacional para la plataforma AquaLife: modelo "
            "entidad-relación, normalización y consultas SQL."
        ),
    },
]

# Línea de tiempo. estado: "logrado" (línea continua) o "planeado" (punteada).
HITOS: list[dict[str, str]] = [
    {"etiqueta": "Primer año", "estado": "logrado", "detalle": "Fundamentos: razonar, calcular e interpretar."},
    {"etiqueta": "Proyectos", "estado": "logrado", "detalle": "Análisis exploratorio y base de datos AquaLife."},
    {"etiqueta": "Proyecto personal", "estado": "planeado", "detalle": "Cada uno desarrolla una idea propia."},
    {"etiqueta": "Proyectos del dpto. de Estadística", "estado": "planeado", "detalle": "Aportar a los proyectos que asigne MATCOM."},
]

ESCENAS: list[tuple[str, str]] = [
    ("inicio", "Inicio"),
    ("personas", "Quiénes somos"),
    ("skills", "Hard skills"),
    ("ruta", "Ruta académica"),
    ("praxis", "Proyectos"),
    ("futuro", "Lo que viene"),
]

#=====================================================================
# 2. ESTILO
# =====================================================================


def inyectar_css() -> None:
    st.markdown(
        f"""
        <style>
        .block-container {{ max-width: 1150px; padding-top: 2rem; }}
        header[data-testid="stHeader"] {{ background: transparent; }}
        h1, h2, h3 {{ color: {COLOR["Darío"]}; letter-spacing: -0.01em; }}
        .escena {{ height: 14vh; }}
        .lead {{ font-size: 1.25rem; line-height: 1.6; max-width: 62ch; }}
        .nav {{ position: fixed; right: 22px; top: 38%; z-index: 999; }}
        .nav a {{ display: block; color: {COLOR["texto"]}; opacity: .45; text-decoration: none;
                  margin: 9px 0; font-size: 13px; text-align: right; transition: opacity .2s; }}
        .nav a:hover {{ opacity: 1; color: {COLOR["Darío"]}; }}
        .persona {{ border-left: 4px solid; padding: .4rem 0 .4rem 1rem; margin-bottom: 1.2rem; }}
        .persona h3 {{ margin: 0 0 .3rem 0; }}
        .persona p {{ margin: 0; }}
        .proyecto {{ background: {COLOR["panel"]}; border-radius: 10px; padding: 1.1rem 1.3rem;
                     border-top: 3px solid {COLOR["Darío"]}; height: 100%; }}
        .proyecto h3 {{ margin-top: 0; }}
        .proyecto .tipo {{ color: {COLOR["tenue"]}; font-size: .9rem; }}
        .indicio {{ color: {COLOR["tenue"]}; font-size: .95rem; }}
        @media (max-width: 800px) {{ .nav {{ display: none; }} }}
        </style>
        """,
        unsafe_allow_html=True,
    )


def barra_navegacion() -> None:
    enlaces: str = "".join(
        f'<a href="#{id_}" target="_self">{nombre} ●</a>' for id_, nombre in ESCENAS
    )
    st.markdown(f'<div class="nav">{enlaces}</div>', unsafe_allow_html=True)


def ancla(id_: str) -> None:
    st.markdown(f'<div id="{id_}" class="escena"></div>', unsafe_allow_html=True)


def estilo_figura(fig: go.Figure, alto: int = 460) -> go.Figure:
    fig.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font={"color": COLOR["texto"], "size": 14},
        height=alto,
        margin={"l": 10, "r": 10, "t": 30, "b": 10},
        legend={"orientation": "h", "y": -0.12},
    )
    return fig


# =====================================================================
# 3. GRÁFICOS
# =====================================================================


def grafico_radar() -> go.Figure:
    ejes: list[str] = list(HABILIDADES[DARIO].keys())
    fig: go.Figure = go.Figure()
    for persona, valores in HABILIDADES.items():
        v: list[int] = [valores[e] for e in ejes]
        fig.add_trace(
            go.Scatterpolar(
                r=v + v[:1],
                theta=ejes + ejes[:1],
                name=persona,
                fill="toself",
                opacity=0.55,
                line={"color": COLOR[persona], "width": 2},
                hovertemplate=persona + " · %{theta}: %{r}<extra></extra>",
            )
        )
    fig.update_layout(
        polar={
            "bgcolor": "rgba(0,0,0,0)",
            "radialaxis": {"range": [0, 5], "tickvals": [1, 2, 3, 4, 5], "gridcolor": "#2A3A6A"},
            "angularaxis": {"gridcolor": "#2A3A6A"},
        }
    )
    return estilo_figura(fig, alto=520)


def grafico_notas(capas: list[str]) -> go.Figure:
    """Gráfico de mancuernas: una fila por asignatura, un punto por persona."""
    df: pd.DataFrame = NOTAS[NOTAS["capa"].isin(capas)].reset_index(drop=True)
    n: int = len(df)
    y_base: list[int] = [n - 1 - i for i in range(n)]  # primera asignatura arriba
    fig: go.Figure = go.Figure()

    for i, fila in df.iterrows():
        fig.add_trace(
            go.Scatter(
                x=[fila[DARIO], fila[FABIAN]], y=[y_base[i]] * 2, mode="lines",
                line={"color": "#3A4C7A", "width": 3}, hoverinfo="skip", showlegend=False,
            )
        )
    for persona, desplazamiento in ((DARIO, 0.12), (FABIAN, -0.12)):
        fig.add_trace(
            go.Scatter(
                x=df[persona], y=[y + desplazamiento for y in y_base], mode="markers",
                name=persona, marker={"size": 15, "color": COLOR[persona]},
                customdata=df["asignatura"],
                hovertemplate="%{customdata}<br>" + persona + ": %{x}<extra></extra>",
            )
        )
    fig.update_layout(
        xaxis={"range": [2.5, 5.5], "tickvals": [3, 4, 5], "title": "Nota", "gridcolor": "#1B2B5A"},
        yaxis={"tickvals": y_base, "ticktext": df["asignatura"].tolist(), "showgrid": False},
    )
    return estilo_figura(fig, alto=max(320, 62 * n + 110))


def grafico_futuro() -> go.Figure:
    """Línea de tiempo: continua en lo logrado, punteada en lo planeado."""
    x: list[int] = list(range(len(HITOS)))
    fig: go.Figure = go.Figure()
    for i in range(len(HITOS) - 1):
        planeado: bool = HITOS[i + 1]["estado"] == "planeado"
        fig.add_trace(
            go.Scatter(
                x=[x[i], x[i + 1]], y=[0, 0], mode="lines", hoverinfo="skip", showlegend=False,
                line={"color": COLOR["Darío"], "width": 4, "dash": "dot" if planeado else "solid"},
            )
        )
    for i, h in enumerate(HITOS):
        logrado: bool = h["estado"] == "logrado"
        fig.add_trace(
            go.Scatter(
                x=[i], y=[0], mode="markers+text", text=[h["etiqueta"]], textposition="top center",
                showlegend=False,
                marker={
                    "size": 22,
                    "color": COLOR["Darío"] if logrado else COLOR["fondo"],
                    "line": {"color": COLOR["Darío"], "width": 3},
                },
                hovertemplate=f"{h['etiqueta']}<br>{h['detalle']}<extra></extra>",
            )
        )
    fig.update_layout(
        xaxis={"visible": False, "range": [-0.6, len(HITOS) - 0.4]},
        yaxis={"visible": False, "range": [-1, 1]},
    )
    return estilo_figura(fig, alto=280)


# =====================================================================
# 4. ESCENAS
# =====================================================================

inyectar_css()
barra_navegacion()

# --- Escena 1: Inicio ---
ancla("inicio")
st.title("Esta es nuestra historia")
st.markdown(
    '<p class="lead">Hola, somos <b>Darío Quintana</b> y <b>Fabián Cabrera</b>, estudiantes de '
    "Ciencia de Datos en MATCOM, Universidad de La Habana.</p>",
    unsafe_allow_html=True,
)
st.markdown('<p class="indicio">Baja para seguir leyendo ↓</p>', unsafe_allow_html=True)

# --- Escena 2: Quiénes somos ---
ancla("personas")
st.header("Quiénes somos más allá del código")
st.markdown(
    '<p class="lead">Antes de los datos, estamos las personas. La creatividad, la paciencia y la '
    "estrategia que ponemos en lo que nos gusta son las mismas que traemos a nuestros proyectos.</p>",
    unsafe_allow_html=True,
)
col_a, col_b = st.columns(2)
for col, persona in ((col_a, DARIO), (col_b, FABIAN)):
    with col:
        st.markdown(
            f'<div class="persona" style="border-color:{COLOR[persona]}">'
            f'<h3 style="color:{COLOR[persona]}">{persona}</h3><p>{PASATIEMPOS[persona]}</p></div>',
            unsafe_allow_html=True,
        )

# --- Escena 3: Hard skills (radar) ---
ancla("skills")
st.header("Nuestras hard skills")
izq, der = st.columns([2, 3])
with izq:
    st.markdown(
        "Nuestro perfil no es homogéneo, y eso es nuestra mayor ventaja.\n\n"
        f"**{DARIO}** tiene una base sólida en programación orientada a objetos y funcional: "
        "su fortaleza está en la arquitectura del código.\n\n"
        f"**{FABIAN}** tiene una intuición y una capacidad de abstracción matemática "
        "especiales, y domina la estadística y el álgebra.\n\n"
        "Lo que uno ve como estructura, el otro lo ve como patrón. Esa complementariedad nos "
        "permite abordar un proyecto desde el rigor lógico hasta la interpretación, y entregar "
        "resultados de calidad con tranquilidad."
    )
    st.caption("Pasa el cursor sobre el radar para ver cada valor.")
with der:
    st.plotly_chart(grafico_radar(), width="stretch")

# --- Escena 4: Ruta académica ---
ancla("ruta")
st.header("Nuestra ruta académica")
izq, der = st.columns([2, 3])
with izq:
    st.markdown("**Lo que nos propone el primer año, y lo que ya logramos:**")
    for objetivo in OBJETIVOS_PRIMER_ANIO:
        st.markdown(f"✓ {objetivo}")
with der:
    capa_sel: str = st.radio(
        "Ver asignaturas de",
        ["Todas", "Razonar", "Calcular", "Interpretar"],
        horizontal=True,
    )
    capas: list[str] = ["Razonar", "Calcular", "Interpretar"] if capa_sel == "Todas" else [capa_sel]
    st.plotly_chart(grafico_notas(capas), width="stretch")
    st.caption(
        "Primero aprendimos a razonar, después a calcular y después a mirar los datos. "
        "Donde los puntos se separan, nos complementamos."
    )

# --- Escena 5: Praxis (proyectos) ---
ancla("praxis")
st.header("De la teoría a la práctica")
st.markdown(
    '<p class="lead">No nos quedamos en la teoría: la materializamos trabajando en equipo en '
    "dos proyectos.</p>",
    unsafe_allow_html=True,
)
cols = st.columns(len(PROYECTOS))
for col, p in zip(cols, PROYECTOS):
    with col:
        st.markdown(
            f'<div class="proyecto"><div class="tipo">{p["tipo"]}</div>'
            f'<h3>{p["nombre"]}</h3><p>{p["descripcion"]}</p></div>',
            unsafe_allow_html=True,
        )

# --- Escena 6: Futuro ---
ancla("futuro")
st.header("Lo que viene")
st.markdown(
    '<p class="lead">Sabemos que apenas estamos acumulando experiencia. Nuestra filosofía es '
    "clara: aprendizaje continuo y trabajo en equipo.</p>",
    unsafe_allow_html=True,
)
st.plotly_chart(grafico_futuro(), width="stretch")
st.markdown(
    "La línea continua es lo que ya hicimos. La punteada es lo que queremos hacer: un proyecto "
    "personal cada uno y aportar nuestro conocimiento a los proyectos que asigne el "
    "departamento de Estadística de MATCOM."
)
st.markdown('<div class="escena"></div>', unsafe_allow_html=True)

