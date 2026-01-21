# app.py
import streamlit as st
from streamlit_option_menu import option_menu
import os


st.set_page_config(
    page_title="Météo Maroc & Monde",
    page_icon="🌤️",
    layout="wide",
    initial_sidebar_state="expanded"
)

hide_pages_menu = """
<style>
/* Cache le menu des pages (app, home, about...) */
section[data-testid="stSidebar"] div[data-testid="stSidebarNav"] {
    display: none;
}

/* Optionnel : enlève l’espace vide en haut */
section[data-testid="stSidebar"] > div:first-child {
    padding-top: 0;
}
</style>
"""
st.markdown(hide_pages_menu, unsafe_allow_html=True)
# Charger le CSS
with open("assets/style.css") as f:
    st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

# Menu latéral
with st.sidebar:
    selected = option_menu(
        menu_title="Navigation",
        options=["Accueil", "Météo par Ville", "À propos"],
        icons=["house-fill", "cloud-sun-fill", "info-circle-fill"],
        menu_icon="cast",
        default_index=0,
        styles={
            "container": {"padding": "5px", "background-color": "#0e1a40"},
            "icon": {"color": "#00d4ff", "font-size": "20px"},
            "nav-link": {"color": "#ffffff", "font-size": "16px", "text-align": "left"},
            "nav-link-selected": {"background-color": "#00b4d8"},
        }
    )

# Charger la page correspondante
if selected == "Accueil":
    import pages.home as page
    page.show()
elif selected == "Météo par Ville":
    import pages.weather as page
    page.show()
elif selected == "À propos":
    import pages.about as page
    page.show()