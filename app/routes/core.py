from flask import Blueprint, request, current_app, jsonify, g
from app.helpers.token_required import token_required

test_bp = Blueprint("test", __name__)
health_bp = Blueprint("health", __name__)

@test_bp.get("/test")
def test_route():
    config_name = current_app.config["CONFIG_NAME"]
    debug = current_app.config["DEBUG"]
    db_uri = current_app.config["SQLALCHEMY_DATABASE_URI"]
    app_mode = current_app.config["APP_MODE"]
    return jsonify({"name": config_name, "debug": debug, "db_uri": db_uri, "app_mode": app_mode})

@health_bp.get("/health")
@token_required
def health_check():
    return jsonify({
        "message": "health check good!",
        "user_id": g.user_id
        }), 200