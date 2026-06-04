from flask import Blueprint, request, jsonify
from Backend.services.events_service import (
    get_eventbrite_events,
    get_eventbrite_categories,
    get_bandsintown_events,
    get_bandsintown_nearby,
    get_combined_events
)
from datetime import datetime, timedelta

events_bp = Blueprint("events", __name__)


@events_bp.get("/nearby")
def events_nearby():
    lat = request.args.get("lat")
    lon = request.args.get("lon")
    radius = request.args.get("radius_km", 10)
    query = request.args.get("query")

    if not lat or not lon:
        return jsonify({"error": "Missing lat or lon"}), 400

    return jsonify(get_eventbrite_events(float(lat), float(lon), int(radius), query))


@events_bp.get("/search")
def events_search():
    lat = request.args.get("lat")
    lon = request.args.get("lon")
    q = request.args.get("query")

    if not lat or not lon or not q:
        return jsonify({"error": "Missing lat, lon, or query"}), 400

    return jsonify(get_eventbrite_events(float(lat), float(lon), 10, q))


@events_bp.get("/today")
def events_today():
    lat = request.args.get("lat")
    lon = request.args.get("lon")

    if not lat or not lon:
        return jsonify({"error": "Missing lat or lon"}), 400

    today = datetime.utcnow().strftime("%Y-%m-%dT00:00:00Z")
    tomorrow = (datetime.utcnow() + timedelta(days=1)).strftime("%Y-%m-%dT00:00:00Z")

    return jsonify(get_eventbrite_events(float(lat), float(lon), 10, None, today, tomorrow))


@events_bp.get("/this_weekend")
def events_weekend():
    lat = request.args.get("lat")
    lon = request.args.get("lon")

    if not lat or not lon:
        return jsonify({"error": "Missing lat or lon"}), 400

    today = datetime.utcnow()
    saturday = today + timedelta(days=(5 - today.weekday()) % 7)
    sunday = saturday + timedelta(days=1)

    start = saturday.strftime("%Y-%m-%dT00:00:00Z")
    end = sunday.strftime("%Y-%m-%dT23:59:59Z")

    return jsonify(get_eventbrite_events(float(lat), float(lon), 10, None, start, end))


@events_bp.get("/categories")
def events_categories():
    return jsonify(get_eventbrite_categories())


@events_bp.get("/music_nearby")
def music_nearby():
    lat = request.args.get("lat")
    lon = request.args.get("lon")

    if not lat or not lon:
        return jsonify({"error": "Missing lat or lon"}), 400

    return jsonify(get_bandsintown_nearby(float(lat), float(lon)))


@events_bp.get("/artist")
def events_artist():
    artist = request.args.get("artist")
    if not artist:
        return jsonify({"error": "Missing artist"}), 400

    return jsonify(get_bandsintown_events(artist))


@events_bp.get("/combined")
def events_combined():
    lat = request.args.get("lat")
    lon = request.args.get("lon")

    if not lat or not lon:
        return jsonify({"error": "Missing lat or lon"}), 400

    return jsonify(get_combined_events(float(lat), float(lon)))