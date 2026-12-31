from .core import test_bp, health_bp
from .auth import auth_bp
from .playlist import playlist_bp

def register_blueprints(app):
    app.register_blueprint(test_bp)
    app.register_blueprint(health_bp)
    app.register_blueprint(auth_bp)
    app.register_blueprint(playlist_bp)