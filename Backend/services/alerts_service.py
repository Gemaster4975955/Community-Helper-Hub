import requests
import xml.etree.ElementTree as ET

BASE_NWS = "https://api.weather.gov"
BASE_FEMA = "https://www.fema.gov/api/open/v2/DisasterDeclarationsSummaries"
AMBER_RSS = "https://www.amberalert.gov/rss/amber_alerts.xml"
FBI_MISSING = "https://api.fbi.gov/@wanted?pageSize=50&sort_on=modified&sort_order=desc"


def get_fema_alerts(state: str):
    url = f"{BASE_FEMA}?state={state.upper()}"
    data = requests.get(url).json()

    alerts = []
    for item in data.get("DisasterDeclarationsSummaries", []):
        alerts.append({
            "id": item.get("disasterNumber"),
            "type": item.get("incidentType"),
            "state": item.get("state"),
            "title": item.get("title"),
            "declaration_date": item.get("declarationDate"),
            "incident_begin": item.get("incidentBeginDate"),
            "incident_end": item.get("incidentEndDate"),
            "summary": item.get("incidentType")
        })

    return {"state": state.upper(), "alerts": alerts}


def get_weather_alerts(state: str):
    url = f"{BASE_NWS}/alerts/active?area={state.upper()}"
    data = requests.get(url).json()

    alerts = []
    for a in data.get("features", []):
        props = a["properties"]
        alerts.append({
            "event": props.get("event"),
            "severity": props.get("severity"),
            "certainty": props.get("certainty"),
            "urgency": props.get("urgency"),
            "headline": props.get("headline"),
            "description": props.get("description"),
            "instruction": props.get("instruction")
        })

    return {"state": state.upper(), "alerts": alerts}


def get_amber_alerts():
    r = requests.get(AMBER_RSS)
    root = ET.fromstring(r.content)

    alerts = []
    for item in root.findall(".//item"):
        alerts.append({
            "title": item.findtext("title"),
            "description": item.findtext("description"),
            "link": item.findtext("link"),
            "pubDate": item.findtext("pubDate")
        })

    return {"alerts": alerts}


def get_missing_persons(state: str):
    data = requests.get(FBI_MISSING).json()

    results = []
    for person in data.get("items", []):
        if person.get("field_offices"):
            if state.lower() in [s.lower() for s in person["field_offices"]]:
                results.append({
                    "name": person.get("title"),
                    "description": person.get("description"),
                    "age": person.get("age_range"),
                    "sex": person.get("sex"),
                    "race": person.get("race"),
                    "url": person.get("url")
                })

    return {"state": state.upper(), "missing_persons": results}