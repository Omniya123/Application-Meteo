# pages/weather.py
import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from utils.api import search_city, get_weather_data
from utils.helpers import get_emoji
from datetime import datetime

def show():
    st.title("Recherche Météo")

    col1, col2 = st.columns([4, 1])
    with col1:
        city = st.text_input("Ville", value="Casablanca", placeholder="Casablanca, Rabat...")
    with col2:
        search = st.button("🔍 Chercher", type="primary", use_container_width=True)

    if city and search:
        with st.spinner("Recherche en cours..."):
            location = search_city(city)
            if not location:
                st.error("Ville non trouvée.")
                return

            data = get_weather_data(location["latitude"], location["longitude"])
            if not data:
                st.error("Données indisponibles.")
                return

            # En-tête
            current = data["current"]
            st.markdown(f"""
                <h1>{location['name']}, {location.get('country_code','?')} {get_emoji(current['weather_code'])}</h1>
                <p style='color:#a0d2ff'>{datetime.fromisoformat(current['time']).strftime('%d %B %Y - %H:%M')}</p>
            """, unsafe_allow_html=True)

            col_l, col_r = st.columns([2, 1.3])

            with col_l:
                temp = current["temperature_2m"]
                feels = current["apparent_temperature"]
                st.metric("Température", f"{temp:.1f}°C", f"Ressenti {feels:.1f}°C")

                c1, c2 = st.columns(2)
                c1.metric("Humidité", f"{current['relative_humidity_2m']}%")
                c2.metric("Vent", f"{current['wind_speed_10m']:.1f} km/h")

            with col_r:
                st.subheader("Localisation")
                df_map = pd.DataFrame({"lat": [location["latitude"]], "lon": [location["longitude"]]})
                fig = px.scatter_mapbox(df_map, lat="lat", lon="lon", zoom=10, height=300)
                fig.update_layout(mapbox_style="carto-darkmatter", margin=dict(t=0, b=0, l=0, r=0))
                fig.update_traces(marker=dict(size=40, color="#00d4ff"))
                st.plotly_chart(fig, use_container_width=True)

            # Graphique horaire
            st.markdown("---")
            st.subheader("Évolution 24h")
            hourly = data["hourly"]
            df_h = pd.DataFrame({
                "Heure": pd.to_datetime(hourly["time"]),
                "Temp": hourly["temperature_2m"]
            })
            fig_h = go.Figure(go.Scatter(x=df_h["Heure"], y=df_h["Temp"], mode='lines+markers', line=dict(color='#00d4ff')))
            fig_h.update_layout(height=380, plot_bgcolor="rgba(0,0,0,0)", paper_bgcolor="rgba(0,0,0,0)", font=dict(color="white"))
            st.plotly_chart(fig_h, use_container_width=True)

            # Prévisions 7 jours
            st.markdown("---")
            st.subheader("7 jours")
            daily = data["daily"]
            cols = st.columns(7)
            for i in range(7):
                with cols[i]:
                    d = datetime.fromisoformat(daily["time"][i])
                    st.markdown(f"**{d.strftime('%a %d')}**")
                    st.markdown(f"<div style='font-size:2.5rem;text-align:center'>{get_emoji(daily['weather_code'][i])}</div>", unsafe_allow_html=True)
                    st.markdown(f"{daily['temperature_2m_min'][i]:.1f} → **{daily['temperature_2m_max'][i]:.1f}** °C")