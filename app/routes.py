from flask import Blueprint, request, current_app, jsonify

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
def health_check():
    return jsonify({"message": "health check good!"})

