import requests
from Backend.utils.geocode import geocode_location

BASE_URL = "https://api.weather.gov"

def get_current_weather(location: str):
    lat, lon = geocode_location(location)
    if not lat:
        return {"error": "Invalid location"}

    point_url = f"{BASE_URL}/points/{lat},{lon}"
    point_data = requests.get(point_url).json()

    forecast_url = point_data["properties"]["forecastHourly"]
    forecast_data = requests.get(forecast_url).json()

    period = forecast_data["properties"]["periods"][0]

    return {
        "location": location,
        "temperature": period["temperature"],
        "temperature_unit": period["temperatureUnit"],
        "wind_speed": period["windSpeed"],
        "wind_direction": period["windDirection"],
        "short_forecast": period["shortForecast"],
        "detailed_forecast": period["detailedForecast"],
        "timestamp": period["startTime"]
    }


def get_forecast(location: str):
    lat, lon = geocode_location(location)
    if not lat:
        return {"error": "Invalid location"}

    point_url = f"{BASE_URL}/points/{lat},{lon}"
    point_data = requests.get(point_url).json()

    forecast_url = point_data["properties"]["forecast"]
    forecast_data = requests.get(forecast_url).json()

    periods = forecast_data["properties"]["periods"]

    cleaned = []
    for p in periods:
        cleaned.append({
            "name": p["name"],
            "temperature": p["temperature"],
            "temperature_unit": p["temperatureUnit"],
            "wind_speed": p["windSpeed"],
            "wind_direction": p["windDirection"],
            "short_forecast": p["shortForecast"],
            "detailed_forecast": p["detailedForecast"],
            "start": p["startTime"],
            "end": p["endTime"]
        })

    return {"location": location, "forecast": cleaned}


def get_weather_alerts(state: str):
    url = f"{BASE_URL}/alerts/active?area={state.upper()}"
    data = requests.get(url).json()

    alerts = []
    for a in data.get("features", []):
        props = a["properties"]
        alerts.append({
            "event": props["event"],
            "severity": props["severity"],
            "certainty": props["certainty"],
            "urgency": props["urgency"],
            "headline": props["headline"],
            "description": props["description"],
            "instruction": props["instruction"]
        })

    return {"state": state.upper(), "alerts": alerts}