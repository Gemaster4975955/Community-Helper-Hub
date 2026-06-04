import requests

HERE_TRAFFIC_INCIDENTS_URL = "https://traffic.ls.hereapi.com/traffic/6.3/incidents.json"
HERE_TRAFFIC_FLOW_URL = "https://traffic.ls.hereapi.com/traffic/6.3/flow.json"
HERE_API_KEY = "YOUR_HERE_API_KEY"


def get_here_traffic_incidents(lat: float, lon: float, radius_km: int = 10):
    params = {
        "apiKey": HERE_API_KEY,
        "prox": f"{lat},{lon},{radius_km * 1000}",
        "criticality": "minor,major"
    }

    try:
        data = requests.get(HERE_TRAFFIC_INCIDENTS_URL, params=params).json()
    except Exception:
        return {"error": "Unable to fetch traffic incidents"}

    incidents = []

    # HERE returns incidents under TRAFFIC_ITEMS > TRAFFIC_ITEM
    items = (
        data.get("TRAFFIC_ITEMS", {})
        .get("TRAFFIC_ITEM", [])
    )

    for item in items:
        info = item.get("TRAFFIC_ITEM_DESCRIPTION", [])
        desc = info[0].get("value") if info else ""

        locs = item.get("LOCATION", {}).get("GEOLOC", {}).get("ORIGIN", {}).get("DISPLAY_POINT", {})
        ilat = locs.get("LATITUDE")
        ilon = locs.get("LONGITUDE")

        incidents.append({
            "id": item.get("TRAFFIC_ITEM_ID"),
            "type": item.get("TRAFFIC_ITEM_TYPE_DESC"),
            "severity": item.get("TRAFFIC_ITEM_SEVERITY_DESC"),
            "description": desc,
            "lat": ilat,
            "lon": ilon,
            "start_time": item.get("START_TIME"),
            "end_time": item.get("END_TIME")
        })

    return {
        "provider": "here",
        "center": {"lat": lat, "lon": lon},
        "radius_km": radius_km,
        "incidents": incidents
    }


def get_here_traffic_flow(lat: float, lon: float):
    params = {
        "apiKey": HERE_API_KEY,
        "prox": f"{lat},{lon},1000"
    }

    try:
        data = requests.get(HERE_TRAFFIC_FLOW_URL, params=params).json()
    except Exception:
        return {"error": "Unable to fetch traffic flow"}

    flow_items = []

    # HERE returns flow data under RWS > RW > FIS > FI
    rws = data.get("RWS", [])
    for rw in rws:
        for fis in rw.get("RW", []):
            for fi in fis.get("FIS", []):
                for seg in fi.get("FI", []):
                    cf_list = seg.get("CF", [])
                    if not cf_list:
                        continue
                    cf = cf_list[0]

                    flow_items.append({
                        "jam_factor": cf.get("JF"),
                        "speed": cf.get("SP"),
                        "free_flow_speed": cf.get("FF"),
                        "confidence": cf.get("CN"),
                        "road_name": seg.get("TMC", {}).get("DE")
                    })

    return {
        "provider": "here",
        "location": {"lat": lat, "lon": lon},
        "flow": flow_items
    }