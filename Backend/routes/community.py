from flask import Blueprint, request, jsonify
from Backend.utils.geocode import validate_coordinates
from Backend.services.community_services import query_osm_places

community_bp = Blueprint("community", __name__)

@community_bp.get("/osm")
def community_osm():
    # Raw query params (strings or None)
    raw_lat = request.args.get("lat")
    raw_lon = request.args.get("lon")
    raw_radius = request.args.get("radius_km")

    # Validate lat/lon BEFORE converting
    lat, lon = validate_coordinates(raw_lat, raw_lon)
    if lat is None or lon is None:
        return jsonify({"error": "Invalid or missing lat/lon"}), 400

    # Validate radius BEFORE converting
    if raw_radius is None:
        radius: float = 5.0
    else:
        try:
            radius = float(raw_radius)
        except (ValueError, TypeError):
            radius = 5.0

    data = query_osm_places(lat, lon, radius)
    return jsonify(data)