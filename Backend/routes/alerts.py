from flask import Blueprint, request, jsonify
from Backend.services.alerts_service import (
    get_fema_alerts,
    get_weather_alerts,
    get_amber_alerts,
    get_missing_persons
)

alerts_bp = Blueprint("alerts", __name__)

@alerts_bp.get("/fema")
def fema_alerts():
    state = request.args.get("state")
    if not state:
        return jsonify({"error": "Missing state parameter"}), 400
    return jsonify(get_fema_alerts(state))

@alerts_bp.get("/weather")
def weather_alerts():
    state = request.args.get("state")
    if not state:
        return jsonify({"error": "Missing state parameter"}), 400
    return jsonify(get_weather_alerts(state))

@alerts_bp.get("/amber")
def amber_alerts():
    return jsonify(get_amber_alerts())

@alerts_bp.get("/missing")
def missing_persons():
    state = request.args.get("state")
    if not state:
        return jsonify({"error": "Missing state parameter"}), 400
    return jsonify(get_missing_persons(state))