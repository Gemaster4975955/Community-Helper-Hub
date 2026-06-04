from flask import Blueprint, request, jsonify
from Backend.services.traffic_service import (
    get_here_traffic_incidents,
    get_here_traffic_flow
)

traffic_bp = Blueprint("traffic", __name__)

@traffic_bp.get("/incidents")
def traffic_incidents():
    lat = request.args.get("lat")
    lon = request.args.get("lon")
    radius = request.args.get("radius_km", 10)

    if not lat or not lon:
        return jsonify({"error": "Missing lat or lon parameter"}), 400

    try:
        lat_f = float(lat)
        lon_f = float(lon)
        radius_i = int(radius)
    except ValueError:
        return jsonify({"error": "Invalid lat, lon, or radius_km"}), 400

    return jsonify(get_here_traffic_incidents(lat_f, lon_f, radius_i))


@traffic_bp.get("/flow")
def traffic_flow():
    lat = request.args.get("lat")
    lon = request.args.get("lon")

    if not lat or not lon:
        return jsonify({"error": "Missing lat or lon parameter"}), 400

    try:
        lat_f = float(lat)
        lon_f = float(lon)
    except ValueError:
        return jsonify({"error": "Invalid lat or lon"}), 400

    return jsonify(get_here_traffic_flow(lat_f, lon_f))