import requests
from Backend.utils.geocode import get_bounding_box

OVERPASS_URL = "https://overpass-api.de/api/interpreter"

EMERGENCY_AMENITIES = [
    'amenity=hospital',
    'amenity=clinic',
    'amenity=police',
    'amenity=fire_station',
    'amenity=ambulance_station'
]

def get_emergency_resources():
    return {
        "emergency_services": {
            "label": "Emergency services",
            "description": "For immediate danger, medical emergencies, fires, or urgent safety threats.",
            "type": "phone",
            "number": "911"
        },
        "mental_health_hotline": {
            "label": "Mental health crisis line",
            "description": "For overwhelming distress or urgent emotional support.",
            "type": "phone",
            "number": "988"
        },
        "text_crisis_line": {
            "label": "Text-based crisis support",
            "description": "For when you prefer to text with a trained crisis supporter.",
            "type": "text",
            "keyword": "HOME",
            "shortcode": "741741"
        }
    }


def get_nearby_emergency_services(lat: float, lon: float, radius_km: float):
    bbox = get_bounding_box(lat, lon, radius_km)

    filters = "\n".join(
        f'node["{tag.split("=")[0]}"="{tag.split("=")[1]}"]({bbox["south"]},{bbox["west"]},{bbox["north"]},{bbox["east"]});'
        for tag in EMERGENCY_AMENITIES
    )

    query = f"""
    [out:json];
    (
      {filters}
    );
    out center;
    """

    response = requests.post(OVERPASS_URL, data={"data": query})
    return response.json()