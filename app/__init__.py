from flask import Flask, jsonify
from .extensions import db, migrate
from .models import User
from .routes import register_blueprints
from .config import DevelopmentConfig, TestingConfig, ProductionConfig

def create_app(config_name):
    app = Flask(__name__)
    app.config["CONFIG_NAME"] = config_name

    config_classes = {
        "development": DevelopmentConfig,
        "testing": TestingConfig,
        "production": ProductionConfig
    }
    
    config_class = config_classes[config_name]
    app.config.from_object(config_class)

    db.init_app(app)
    migrate.init_app(app, db)
    register_blueprints(app)
    
    @app.errorhandler(400)
    def bad_request_handler(error):
        return jsonify({
            "error": "validation_error",
            "message": "missing required fields"
        }), 400
    
    @app.errorhandler(401)
    def unauthenticated_error_handler(error):
        return jsonify({
            "error": "authentication_error",
            "message": "You are not authenticated"
        }), 401
    
    @app.errorhandler(403)
    def forbidden_error_handler(error):
        return jsonify({
            "error": "authorization_error",
            "message": "You do not have permission to access resource"
        }), 403

    @app.errorhandler(404)
    def not_found_error_handler(error):
        return jsonify({
            "error": "not_found",
            "message": "Resource you are looking for is not found"
        }), 404
    
    return app
