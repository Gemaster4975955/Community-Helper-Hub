from Backend.utils.geocode import get_bounding_box
import requests

OVERPASS_URL = "https://overpass-api.de/api/interpreter"

def query_osm_places(lat: float, lon: float, radius_km: float = 5.0):
    bbox = get_bounding_box(lat, lon, radius_km)

    query = f"""
    [out:json];
    (
      node["amenity"]( {bbox['south']}, {bbox['west']}, {bbox['north']}, {bbox['east']} );
      way["amenity"]( {bbox['south']}, {bbox['west']}, {bbox['north']}, {bbox['east']} );
      relation["amenity"]( {bbox['south']}, {bbox['west']}, {bbox['north']}, {bbox['east']} );
    );
    out center;
    """

    response = requests.post(OVERPASS_URL, data={"data": query})
    return response.json()