# utils/helpers.py

def get_emoji(code):
    mapping = {0: "☀️", 1: "🌤️", 2: "⛅", 3: "☁️", 45: "🌫️", 61: "🌧️", 71: "❄️", 95: "⛈️"}
    return mapping.get(code, "🌤️")