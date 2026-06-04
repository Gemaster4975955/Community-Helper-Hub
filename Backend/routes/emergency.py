from flask import Blueprint, jsonify, request
from Backend.utils.geocode import validate_coordinates
from Backend.services.emergency_service import get_emergency_resources, get_nearby_emergency_services

emergency_bp = Blueprint("emergency", __name__)

@emergency_bp.get("/emergency/resources")
def emergency_resources():
    return jsonify(get_emergency_resources())


@emergency_bp.get("/emergency/services")
def emergency_services():
    raw_lat = request.args.get("lat")
    raw_lon = request.args.get("lon")
    raw_radius = request.args.get("radius_km")

    lat, lon = validate_coordinates(raw_lat, raw_lon)
    if lat is None or lon is None:
        return jsonify({"error": "Invalid or missing lat/lon"}), 400

    try:
        radius = float(raw_radius) if raw_radius else 5.0
    except:
        radius = 5.0

    data = get_nearby_emergency_services(lat, lon, radius)
    return jsonify(data)