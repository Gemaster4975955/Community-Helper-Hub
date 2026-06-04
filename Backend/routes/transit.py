from flask import Blueprint, request, jsonify
from Backend.services.transit_service import (
    get_transit_schedule,
    get_transit_realtime
)

transit_bp = Blueprint("transit", __name__)

@transit_bp.get("/schedule")
def transit_schedule():
    system = request.args.get("system")
    route = request.args.get("route")

    if not system or not route:
        return jsonify({"error": "Missing system or route parameter"}), 400

    return jsonify(get_transit_schedule(system, route))


@transit_bp.get("/realtime")
def transit_realtime():
    system = request.args.get("system")
    stop = request.args.get("stop")

    if not system or not stop:
        return jsonify({"error": "Missing system or stop parameter"}), 400

    return jsonify(get_transit_realtime(system, stop))