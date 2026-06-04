from flask import Blueprint, request, jsonify
from Backend.services.weather_service import (
    get_current_weather,
    get_forecast,
    get_weather_alerts
)

weather_bp = Blueprint("weather", __name__)

@weather_bp.get("/current")
def current_weather():
    def _get_param(name: str) -> str:
        data = request.get_json(silent=True) or {}
        return (request.args.get(name) or data.get(name) or request.form.get(name) or "").strip()

    location = _get_param("location")
    if not location:
        return jsonify({"error": "Missing 'location' parameter"}), 400

    return jsonify(get_current_weather(location))

@weather_bp.get("/forecast")
def forecast_weather():
    def _get_param(name: str) -> str:
        data = request.get_json(silent=True) or {}
        return (request.args.get(name) or data.get(name) or request.form.get(name) or "").strip()

    location = _get_param("location")
    if not location:
        return jsonify({"error": "Missing 'location' parameter"}), 400

    return jsonify(get_forecast(location))

@weather_bp.get("/alerts")
def weather_alerts():
    def _get_param(name: str) -> str:
        data = request.get_json(silent=True) or {}
        return (request.args.get(name) or data.get(name) or request.form.get(name) or "").strip()

    state = _get_param("state")
    if not state:
        return jsonify({"error": "Missing 'state' parameter"}), 400

    return jsonify(get_weather_alerts(state))