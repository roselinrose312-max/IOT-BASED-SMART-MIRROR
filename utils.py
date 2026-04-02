"""
utils.py
--------
API helpers for Weather (OpenWeatherMap) and News (NewsAPI).
Replace API keys below with your own keys.
"""

import requests

# ── Add your API keys here ──────────────────────────────────
WEATHER_API_KEY = "YOUR_OPENWEATHERMAP_API_KEY"
NEWS_API_KEY    = "YOUR_NEWSAPI_KEY"
# ────────────────────────────────────────────────────────────


WEATHER_TIPS = {
    "Clear":          "Great day! Sunscreen recommended.",
    "Clouds":         "Mild weather — good for a walk.",
    "Rain":           "Carry an umbrella today.",
    "Thunderstorm":   "Stay indoors if possible.",
    "Snow":           "Dress warmly and drive carefully.",
    "Mist":           "Visibility may be low — drive slow.",
    "Haze":           "Air quality may be poor — mask up.",
}


def get_weather(city: str) -> dict | None:
    """Fetch current weather for a city. Returns dict or None on error."""
    if WEATHER_API_KEY == "YOUR_OPENWEATHERMAP_API_KEY":
        # Return mock data when no key is provided
        return {
            "temp": 34,
            "humidity": 58,
            "wind": 14,
            "condition": "Partly Cloudy",
            "tip": "Wear light clothes and stay hydrated.",
        }
    try:
        url = (
            f"https://api.openweathermap.org/data/2.5/weather"
            f"?q={city}&appid={WEATHER_API_KEY}&units=metric"
        )
        r = requests.get(url, timeout=5)
        r.raise_for_status()
        data = r.json()
        condition = data["weather"][0]["main"]
        return {
            "temp":      round(data["main"]["temp"]),
            "humidity":  data["main"]["humidity"],
            "wind":      round(data["wind"]["speed"] * 3.6),   # m/s → km/h
            "condition": data["weather"][0]["description"].title(),
            "tip":       WEATHER_TIPS.get(condition, "Have a great day!"),
        }
    except Exception:
        return None


def get_news(category: str = "technology") -> list | None:
    """Fetch top news headlines. Returns list of article dicts or None."""
    if NEWS_API_KEY == "YOUR_NEWSAPI_KEY":
        # Return mock headlines when no key is provided
        mock = [
            {"title": "AI breakthrough in medical imaging",
             "description": "Researchers achieve 95% accuracy in early detection.",
             "url": "https://example.com"},
            {"title": "Climate summit reaches new agreement",
             "description": "Nations commit to revised carbon goals by 2035.",
             "url": "https://example.com"},
            {"title": "Stock markets reach all-time high",
             "description": "Tech sector leads gains across major indices.",
             "url": "https://example.com"},
            {"title": "Space agency announces Mars mission update",
             "description": "Launch window confirmed for late 2026.",
             "url": "https://example.com"},
            {"title": "Global health report highlights progress",
             "description": "Life expectancy improves in 150 countries.",
             "url": "https://example.com"},
        ]
        return mock
    try:
        url = (
            f"https://newsapi.org/v2/top-headlines"
            f"?category={category}&language=en&apiKey={NEWS_API_KEY}"
        )
        r = requests.get(url, timeout=5)
        r.raise_for_status()
        return r.json().get("articles", [])
    except Exception:
        return None
