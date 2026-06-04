import requests

# Unified registry of major U.S. transit systems
TRANSIT_SYSTEMS = {
    "mta": {
        "static": "https://api.mta.info/gtfs",
        "realtime": "https://api.mta.info/gtfs-rt"
    },
    "njtransit": {
        "static": "https://www.njtransit.com/gtfs/bus",
        "realtime": "https://api.njtransit.com/real-time/bus"
    },
    "septa": {
        "static": "https://www3.septa.org/developer/gtfs",
        "realtime": "https://www3.septa.org/realtime"
    },
    "mbta": {
        "static": "https://cdn.mbta.com/gtfs",
        "realtime": "https://cdn.mbta.com/realtime"
    },
    "wmata": {
        "static": "https://api.wmata.com/gtfs",
        "realtime": "https://api.wmata.com/gtfs-rt"
    },
    "cta": {
        "static": "https://www.transitchicago.com/downloads/gtfs",
        "realtime": "https://www.transitchicago.com/downloads/gtfs-rt"
    },
    "metra": {
        "static": "https://metrarail.com/developers/gtfs",
        "realtime": "https://gtfsrt.metrarail.com"
    },
    "lametro": {
        "static": "https://gtfs.metro.net",
        "realtime": "https://api.metro.net/gtfs-rt"
    },
    "bart": {
        "static": "https://www.bart.gov/dev/gtfs",
        "realtime": "https://api.bart.gov/gtfsrt"
    },
    "caltrain": {
        "static": "https://www.caltrain.com/gtfs",
        "realtime": "https://www.caltrain.com/gtfs-rt"
    },
    "trimet": {
        "static": "https://developer.trimet.org/gtfs",
        "realtime": "https://developer.trimet.org/gtfs/rt"
    },
    "soundtransit": {
        "static": "https://www.soundtransit.org/gtfs",
        "realtime": "https://api.soundtransit.org/gtfs-rt"
    },
    "kingcounty": {
        "static": "https://kingcounty.gov/gtfs",
        "realtime": "https://kingcounty.gov/gtfs-rt"
    },
    "martatransit": {
        "static": "https://itsmarta.com/gtfs",
        "realtime": "https://itsmarta.com/gtfs-rt"
    },
    "miamidade": {
        "static": "https://www.miamidade.gov/transit/gtfs",
        "realtime": "https://www.miamidade.gov/transit/gtfs-rt"
    },
    "houstonmetro": {
        "static": "https://www.ridemetro.org/gtfs",
        "realtime": "https://www.ridemetro.org/gtfs-rt"
    },
    "dart": {
        "static": "https://www.dart.org/gtfs",
        "realtime": "https://www.dart.org/gtfs-rt"
    },
    "valleymetro": {
        "static": "https://www.valleymetro.org/gtfs",
        "realtime": "https://www.valleymetro.org/gtfs-rt"
    },
    "rtd": {
        "static": "https://www.rtd-denver.com/gtfs",
        "realtime": "https://www.rtd-denver.com/gtfs-rt"
    }
}


def get_transit_schedule(system: str, route: str):
    system = system.lower()

    if system not in TRANSIT_SYSTEMS:
        return {"error": "Unsupported transit system"}

    static_url = TRANSIT_SYSTEMS[system]["static"]
    url = f"{static_url}/{route}.json"

    try:
        data = requests.get(url).json()
    except Exception:
        return {"error": "Unable to fetch schedule"}

    trips = []
    for trip in data.get("trips", []):
        trips.append({
            "trip_id": trip.get("trip_id"),
            "start_time": trip.get("start_time"),
            "end_time": trip.get("end_time"),
            "service_id": trip.get("service_id")
        })

    return {
        "system": system,
        "route": route,
        "schedule": trips
    }


def get_transit_realtime(system: str, stop: str):
    system = system.lower()

    if system not in TRANSIT_SYSTEMS:
        return {"error": "Unsupported transit system"}

    realtime_url = TRANSIT_SYSTEMS[system]["realtime"]
    url = f"{realtime_url}?stop={stop}"

    try:
        data = requests.get(url).json()
    except Exception:
        return {"error": "Unable to fetch real-time data"}

    arrivals = []
    for a in data.get("arrivals", []):
        arrivals.append({
            "route": a.get("route"),
            "vehicle_id": a.get("vehicle_id"),
            "arrival_time": a.get("arrival_time"),
            "status": a.get("status")
        })

    return {
        "system": system,
        "stop": stop,
        "arrivals": arrivals
    }