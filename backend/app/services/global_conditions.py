import json
from datetime import datetime, timezone
from typing import Any, Dict, List
from urllib.parse import urlencode
from urllib.request import urlopen


WEATHER_CODES = {
    0: "Clear", 1: "Mainly clear", 2: "Partly cloudy", 3: "Overcast",
    45: "Fog", 48: "Rime fog", 51: "Light drizzle", 53: "Drizzle",
    55: "Heavy drizzle", 61: "Light rain", 63: "Rain", 65: "Heavy rain",
    71: "Light snow", 73: "Snow", 75: "Heavy snow", 80: "Showers",
    81: "Rain showers", 82: "Heavy showers", 95: "Thunderstorm",
}


def fetch_global_conditions(corridors: List[Dict[str, Any]]) -> Dict[str, Any]:
    conditions = []
    for corridor in corridors:
        query = urlencode({
            "latitude": corridor["latitude"],
            "longitude": corridor["longitude"],
            "current": "temperature_2m,wind_speed_10m,precipitation,weather_code",
            "wind_speed_unit": "kmh",
            "timezone": "UTC",
        })
        try:
            with urlopen(f"https://api.open-meteo.com/v1/forecast?{query}", timeout=5) as response:
                current = json.loads(response.read())["current"]
            conditions.append({
                "corridor": corridor["id"],
                "observed_at": current["time"],
                "temperature_c": current["temperature_2m"],
                "wind_kmh": current["wind_speed_10m"],
                "precipitation_mm": current["precipitation"],
                "summary": WEATHER_CODES.get(current["weather_code"], "Changing conditions"),
                "source": "Open-Meteo",
            })
        except (OSError, KeyError, TypeError, ValueError):
            conditions.append({
                "corridor": corridor["id"],
                "observed_at": datetime.now(timezone.utc).isoformat(),
                "temperature_c": None,
                "wind_kmh": None,
                "precipitation_mm": None,
                "summary": "Conditions unavailable",
                "source": "fallback",
            })
    return {"conditions": conditions, "refreshed_at": datetime.now(timezone.utc).isoformat()}