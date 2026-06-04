from flask import Blueprint, request, jsonify
from Backend.services.news_service import (
    get_local_news,
    get_national_news,
    get_topic_news
)

news_bp = Blueprint("news", __name__)

@news_bp.get("/local")
def local_news():
    state = request.args.get("state")
    if not state:
        return jsonify({"error": "Missing state parameter"}), 400
    return jsonify(get_local_news(state))

@news_bp.get("/national")
def national_news():
    return jsonify(get_national_news())

@news_bp.get("/topic")
def topic_news():
    keyword = request.args.get("keyword")
    if not keyword:
        return jsonify({"error": "Missing keyword parameter"}), 400
    return jsonify(get_topic_news(keyword))