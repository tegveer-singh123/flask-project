from flask import Blueprint, request, jsonify
from flask_jwt_extended import create_access_token
import os

auth_bp = Blueprint("auth", __name__)

DEMO_USER = {
    "username": os.environ.get("DEMO_USERNAME", "admin"),
    "password": os.environ.get("DEMO_PASSWORD", "password")
}

@auth_bp.route("/login", methods=["POST"])
def login():
    data = request.get_json() or {}
    username = data.get("username")
    password = data.get("password")
    if username == DEMO_USER["username"] and password == DEMO_USER["password"]:
        token = create_access_token(identity=username)
        return jsonify(access_token=token), 200
    return jsonify({"msg": "Bad credentials"}), 401