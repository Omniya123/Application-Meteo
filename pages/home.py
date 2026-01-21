# pages/home.py
import streamlit as st

def show():
    st.markdown("""
        <div class="hero">
            <h1>Météo Maroc & Monde</h1>
            <h3>Prévisions précises • Sans inscription • Gratuit</h3>
        </div>
    """, unsafe_allow_html=True)

    st.markdown("<br><br>", unsafe_allow_html=True)

    cols = st.columns([1, 2, 1])
    with cols[1]:
        st.markdown("""
            <div class="welcome-card">
                <h2>Bienvenue ! 🌤️</h2>
                <p>
                Découvrez la météo en temps réel et les prévisions sur 7 jours<br>
                pour <b>Casablanca</b>, <b>Rabat</b>, <b>Marrakech</b> ou n'importe où dans le monde.
                </p>
                <p><b>→ Utilisez le menu pour commencer</b></p>
            </div>
        """, unsafe_allow_html=True)

    st.markdown("---")
    col1, col2, col3 = st.columns(3)
    col1.metric("Villes", "195+ pays", "Illimité")
    col2.metric("Mise à jour", "Toutes les heures", "ECMWF/GFS")
    col3.metric("Coût", "0.00 MAD", "Toujours gratuit")