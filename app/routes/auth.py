from flask import Blueprint, request, jsonify
from app.extensions import db
from app.models import User
from werkzeug.security import generate_password_hash, check_password_hash

auth_bp = Blueprint("auth", __name__)

def check_password(email, password):
    user = User.query.filter_by(email=email).first()
    
    if user is None:
        return False, "invalid_credentials"
    if not check_password_hash(user.password_hash, password):
        return False, "invalid_credentials"
    
    user_info = {
        "id": user.id,
        "email": user.email
    }
    
    return True, user_info

def register_user(email, password):
    password_hash = generate_password_hash(password)
    user = User(email=email, password_hash=password_hash)
    try:
        db.session.add(user)
        db.session.commit()
    except Exception:
        db.session.rollback()
        return False, "email_exists", None
    return True, None, user

@auth_bp.post("/register")
def register():
    data = request.get_json()
    if not data:
        return jsonify({
            "error": "validation_error", 
            "message": "Request body must be JSON"
            }), 400

    email = data.get("email")
    password = data.get("password")

    if not email:
        return jsonify({
            "error": "validation_error",
            "message": "Email is required"
            }), 400
    if not isinstance(email, str):
        return jsonify({
            "error": "validation_error",
            "message": "Email must be a string"
        }), 400
    if not password:
        return jsonify({
            "error": "validation_error",
            "message": "Password is required"
        }), 400
    if not isinstance(password, str):
        return jsonify({
            "error": "validation_error",
            "message": "Password must be a string"
        }), 400
    if len(password) < 8:
        return jsonify({
            "error": "validation_error",
            "message": "Password must be at least 8 characters long"
            }), 400

    success, error_code, user = register_user(email, password)

    if not success and error_code == "email_exists":
        return jsonify({
            "error": "conflict",
            "message": "Email is already registered"
        }), 409

    return jsonify({
        "id": user.id,
        "email": email,
        "created_at": user.created_at.isoformat()
        }), 201
    
@auth_bp.get("/debug-password")
def debug_password():
    print(check_password("testuser@example.com", "abcdefgh"))
    print(check_password("testuser@example.com", "wrongpassword"))
    return {"status": "ok"}