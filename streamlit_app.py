"""
Coloquio Internacional Orinoquía 2026 — app de Streamlit.

Muestra la página del evento (index.html) a pantalla completa dentro de Streamlit.
Para desplegar en Streamlit Community Cloud, este archivo debe estar en la raíz
del repositorio junto con `index.html` y `requirements.txt`.
"""

from pathlib import Path
import streamlit as st
import streamlit.components.v1 as components

# --- Configuración de la página ---
st.set_page_config(
    page_title="Coloquio Internacional Orinoquía 2026",
    page_icon="🌿",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# Ocultar el menú, la cabecera y los márgenes de Streamlit para que la
# página del evento se vea a lo ancho, sin recuadros.
st.markdown(
    """
    <style>
      #MainMenu, header, footer {visibility: hidden;}
      .block-container {padding: 0 !important; max-width: 100% !important;}
      [data-testid="stAppViewContainer"] > .main {padding: 0 !important;}
      [data-testid="stHeader"] {display: none;}
    </style>
    """,
    unsafe_allow_html=True,
)

# Altura del lienzo embebido. La página mide ~5.500 px en escritorio;
# si en pantallas angostas se corta, sube este número (o baja si sobra espacio).
ALTURA = 5600

html = Path(__file__).parent.joinpath("index.html").read_text(encoding="utf-8")
components.html(html, height=ALTURA, scrolling=True)
