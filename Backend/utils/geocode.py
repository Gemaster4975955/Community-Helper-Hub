import requests
import math
from typing import Tuple, Union

Number = Union[float, int]


# ---------------------------------------------------------
# Convert a location string into latitude/longitude
# ---------------------------------------------------------
def geocode_location(location: str) -> Tuple[float | None, float | None]:
    url = "https://nominatim.openstreetmap.org/search"
    params = {
        "q": location,
        "format": "json",
        "limit": 1
    }

    r = requests.get(url, params=params, headers={"User-Agent": "CommunityHelperApp"})
    data = r.json()

    if not data:
        return None, None

    return float(data[0]["lat"]), float(data[0]["lon"])


# ---------------------------------------------------------
# Validate lat/lon values (simple sanity check)
# ---------------------------------------------------------
def validate_coordinates(
    lat: Number | str | None,
    lon: Number | str | None
) -> Tuple[float | None, float | None]:
    if lat is None or lon is None:
        return None, None

    try:
        lat_f = float(lat)
        lon_f = float(lon)
    except (ValueError, TypeError):
        return None, None

    if not (-90 <= lat_f <= 90 and -180 <= lon_f <= 180):
        return None, None

    return lat_f, lon_f


# ---------------------------------------------------------
# Compute a bounding box around a point (radius in km)
# ---------------------------------------------------------
def get_bounding_box(
    lat: Number,
    lon: Number,
    radius_km: Number
):
    # Treat all as floats internally
    lat_f = float(lat)
    lon_f = float(lon)
    radius_f = float(radius_km)

    # Earth radius in km
    earth_radius = 6371.0

    # Latitude boundaries
    lat_delta = (radius_f / earth_radius) * (180 / math.pi)
    north = lat_f + lat_delta
    south = lat_f - lat_delta

    # Longitude boundaries (adjust for latitude)
    lon_delta = (radius_f / (earth_radius * math.cos(math.radians(lat_f)))) * (180 / math.pi)
    east = lon_f + lon_delta
    west = lon_f - lon_delta

    return {
        "north": north,
        "south": south,
        "east": east,
        "west": west
    }