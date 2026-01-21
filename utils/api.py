# utils/api.py
import requests
import streamlit as st

@st.cache_data(ttl=1800)
def search_city(city_name):
    try:
        url = "https://geocoding-api.open-meteo.com/v1/search"
        params = {"name": city_name, "count": 1, "language": "fr"}
        r = requests.get(url, params=params, timeout=8)
        data = r.json()
        return data["results"][0] if data.get("results") else None
    except:
        return None

@st.cache_data(ttl=900)
def get_weather_data(lat, lon):
    try:
        url = "https://api.open-meteo.com/v1/forecast"
        params = {
            "latitude": lat, "longitude": lon,
            "current": "temperature_2m,relative_humidity_2m,apparent_temperature,weather_code,wind_speed_10m",
            "hourly": "temperature_2m,weather_code",
            "daily": "weather_code,temperature_2m_max,temperature_2m_min",
            "timezone": "auto", "forecast_days": 7
        }
        r = requests.get(url, params=params, timeout=12)
        return r.json()
    except:
        return None