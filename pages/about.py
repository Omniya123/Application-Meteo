# pages/about.py
import streamlit as st

def show():
    st.title("À propos")
    st.markdown("""
    ### Application Météo Moderne
    
    - **Données** : Open-Meteo (gratuit, sans clé)
    - **Modèles** : ECMWF, GFS, ICON
    - **Graphiques** : Plotly
    - **Carte** : Localisation précise
    - **Créé à** : RABAT 🇲🇦 • Janvier 2026
    
    > Par **Ayoub & Oumnia** – Development Students
    """)