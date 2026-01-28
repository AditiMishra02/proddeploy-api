from flask import Blueprint, jsonify, request
from .auth import generate_token, verify_token

main_routes = Blueprint("main", __name__)

@main_routes.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "ok"}), 200


@main_routes.route("/login", methods=["POST"])
def login():
    data = request.json
    username = data.get("username")

    if not username:
        return jsonify({"error": "Username required"}), 400

    token = generate_token(username)
    return jsonify({"token": token})


@main_routes.route("/items", methods=["GET"])
def get_items():
    token = request.headers.get("Authorization")

    if not token or not verify_token(token):
        return jsonify({"error": "Unauthorized"}), 401

    return jsonify({"items": ["item1", "item2", "item3"]})

