from flask import Flask
from .extensions import db, migrate
from .models import User
from .routes import test_bp, health_bp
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
    
    app.register_blueprint(test_bp)
    app.register_blueprint(health_bp)
    
    return app