import requests
from datetime import datetime, timedelta

# Eventbrite
EVENTBRITE_URL = "https://www.eventbriteapi.com/v3/events/search/"
EVENTBRITE_TOKEN = "YOUR_EVENTBRITE_TOKEN"

# Bandsintown
BANDSINTOWN_URL = "https://rest.bandsintown.com/artists/{artist}/events"
BANDSINTOWN_APP_ID = "YOUR_APP_ID"


# -----------------------------
# EVENTBRITE HELPERS
# -----------------------------

def _eventbrite_request(params):
    headers = {"Authorization": f"Bearer {EVENTBRITE_TOKEN}"}
    try:
        return requests.get(EVENTBRITE_URL, params=params, headers=headers).json()
    except Exception:
        return None


def get_eventbrite_events(lat, lon, radius_km=10, query=None, start=None, end=None):
    params = {
        "location.latitude": lat,
        "location.longitude": lon,
        "location.within": f"{radius_km}km",
        "expand": "venue"
    }

    if query:
        params["q"] = query

    if start:
        params["start_date.range_start"] = start
    if end:
        params["start_date.range_end"] = end

    data = _eventbrite_request(params)
    if not data:
        return {"provider": "eventbrite", "events": []}

    events = []
    for e in data.get("events", []):
        venue = e.get("venue", {})
        events.append({
            "id": e.get("id"),
            "name": e.get("name", {}).get("text"),
            "description": e.get("description", {}).get("text"),
            "start": e.get("start", {}).get("local"),
            "end": e.get("end", {}).get("local"),
            "url": e.get("url"),
            "venue": {
                "name": venue.get("name"),
                "address": venue.get("address", {}).get("localized_address_display"),
                "lat": venue.get("latitude"),
                "lon": venue.get("longitude")
            }
        })

    return {"provider": "eventbrite", "events": events}


def get_eventbrite_categories():
    url = "https://www.eventbriteapi.com/v3/categories/"
    headers = {"Authorization": f"Bearer {EVENTBRITE_TOKEN}"}

    try:
        data = requests.get(url, headers=headers).json()
    except Exception:
        return {"categories": []}

    categories = [
        {"id": c.get("id"), "name": c.get("name")}
        for c in data.get("categories", [])
    ]

    return {"categories": categories}


# -----------------------------
# BANDSINTOWN HELPERS
# -----------------------------

def get_bandsintown_events(artist):
    url = BANDSINTOWN_URL.format(artist=artist)
    params = {"app_id": BANDSINTOWN_APP_ID}

    try:
        data = requests.get(url, params=params).json()
    except Exception:
        return {"provider": "bandsintown", "events": []}

    if isinstance(data, dict) and data.get("error"):
        return {"provider": "bandsintown", "events": []}

    events = []
    for e in data:
        venue = e.get("venue", {})
        events.append({
            "artist": artist,
            "datetime": e.get("datetime"),
            "url": e.get("url"),
            "venue": {
                "name": venue.get("name"),
                "city": venue.get("city"),
                "region": venue.get("region"),
                "country": venue.get("country"),
                "lat": venue.get("latitude"),
                "lon": venue.get("longitude")
            }
        })

    return {"provider": "bandsintown", "artist": artist, "events": events}


def get_bandsintown_nearby(lat, lon):
    url = "https://rest.bandsintown.com/events"
    params = {
        "app_id": BANDSINTOWN_APP_ID,
        "location": f"{lat},{lon}"
    }

    try:
        data = requests.get(url, params=params).json()
    except Exception:
        return {"provider": "bandsintown", "events": []}

    events = []
    for e in data:
        venue = e.get("venue", {})
        lineup = e.get("lineup", [])
        events.append({
            "artists": lineup,
            "datetime": e.get("datetime"),
            "url": e.get("url"),
            "venue": {
                "name": venue.get("name"),
                "city": venue.get("city"),
                "region": venue.get("region"),
                "country": venue.get("country"),
                "lat": venue.get("latitude"),
                "lon": venue.get("longitude")
            }
        })

    return {"provider": "bandsintown", "events": events}


# -----------------------------
# COMBINED
# -----------------------------

def get_combined_events(lat, lon, radius_km=10):
    eb = get_eventbrite_events(lat, lon, radius_km)
    bi = get_bandsintown_nearby(lat, lon)

    return {
        "eventbrite": eb.get("events", []),
        "bandsintown": bi.get("events", [])
    }