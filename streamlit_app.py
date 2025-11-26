import streamlit as st

# ===========================
#   CONFIGURACIÓN DE PÁGINA
# ===========================
st.set_page_config(
    page_title="Marcador ESPN",
    layout="wide",
    page_icon="⚽"
)


# ===========================
#       ESTILOS CSS
# ===========================
st.markdown("""
    <style>
    .marcador-box {
        background-color: #111827;
        color: white;
        padding: 12px 20px;
        border-radius: 14px;
        width: 380px;
        display: flex;
        justify-content: space-between;
        align-items: center;
        font-family: 'Segoe UI', sans-serif;
        border: 2px solid #1f2937;
    }
    .equipo {
        font-size: 1.3rem;
        font-weight: bold;
    }
    .goles {
        font-size: 2rem;
        font-weight: bold;
    }
    .tiempo {
        font-size: 1.1rem;
        background-color: #e11d48;
        padding: 3px 10px;
        border-radius: 6px;
        font-weight: bold;
    }
    </style>
""", unsafe_allow_html=True)

# ===========================
#       PANEL DE CONTROL
# ===========================
with st.sidebar:
    st.header("⚙️ Configuración del marcador")

    equipo1 = st.text_input("Equipo 1", "Barcelona")
    equipo2 = st.text_input("Equipo 2", "Real Madrid")

    gol1 = st.number_input("Goles Equipo 1", min_value=0, max_value=20, value=0)
    gol2 = st.number_input("Goles Equipo 2", min_value=0, max_value=20, value=0)

    tiempo = st.text_input("Tiempo (ej: 45' +2)", "1T - 23'")

# ===========================
#       MARCADOR MINI
# ===========================
st.markdown(
    f"""
    <div class="marcador-box">
        <div class="equipo">{equipo1}</div>
        <div class="goles">{gol1}</div>

        <div class="tiempo">{tiempo}</div>

        <div class="goles">{gol2}</div>
        <div class="equipo">{equipo2}</div>
    </div>
    """,
    unsafe_allow_html=True
)