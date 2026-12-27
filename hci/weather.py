import requests
import pandas as pd
from hci.config import REGIONS

API = "https://api.open-meteo.com/v1/forecast"

def fetch_region_weather(names):
    rows, errors = [], []
    for name in names:
        region = REGIONS[name]
        params = {
            "latitude": region["latitude"],
            "longitude": region["longitude"],
            "current": "temperature_2m,relative_humidity_2m,precipitation,rain,showers,snowfall,wind_speed_10m,wind_direction_10m",
            "daily": "precipitation_sum,rain_sum,snowfall_sum,temperature_2m_min,temperature_2m_max",
            "forecast_days": 1,
            "timezone": "auto"
        }
        try:
            response = requests.get(API, params=params, timeout=20)
            response.raise_for_status()
            payload = response.json()
            current = payload.get("current", {})
            rows.append({
                "location": name,
                "country": region["country"],
                "latitude": region["latitude"],
                "longitude": region["longitude"],
                "observed_at": current.get("time"),
                "temperature_c": current.get("temperature_2m"),
                "humidity_pct": current.get("relative_humidity_2m"),
                "precipitation_mm": current.get("precipitation"),
                "snowfall_mm": current.get("snowfall"),
                "wind_kmh": current.get("wind_speed_10m"),
                "daily_precipitation_mm": (payload.get("daily", {}).get("precipitation_sum") or [None])[0],
                "daily_snowfall_cm": (payload.get("daily", {}).get("snowfall_sum") or [None])[0],
                "data_source": "Open-Meteo forecast API"
            })
        except Exception as exc:
            errors.append(f"{name}: {type(exc).__name__}: {exc}")
    return pd.DataFrame(rows), errors
