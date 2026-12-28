from flask import Blueprint, request, jsonify, current_app, g
from app.extensions import db
from app.models import User
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime, timedelta, timezone
import jwt
from app.helpers.token_required import token_required
from app.services.auth_services import register_user

auth_bp = Blueprint("auth", __name__)

def login_user(email, password):
    user = User.query.filter_by(email=email).first()
    
    if user is None:
        return False, None, "invalid_credentials"
    
    if not check_password_hash(user.password_hash, password):
        return False, None, "invalid_credentials"
    
    user_id = user.id
    jwt_lifetime = current_app.config["JWT_ACCESS_LIFETIME_SECONDS"]
    now = datetime.now(timezone.utc)
    exp = now + timedelta(seconds=jwt_lifetime)
    
    payload = {
        "sub": str(user_id),
        "role": "user",
        "exp": exp
    }
    
    JWT_SECRET = current_app.config["JWT_SECRET"]
    token = jwt.encode(payload, JWT_SECRET, algorithm="HS256")

    user_info = {
        "id": user.id,
        "email": user.email,
        "token": token
    }
    
    return True, user_info, None


# def register_user(email, password):
#     password_hash = generate_password_hash(password)
#     user = User(email=email, password_hash=password_hash)
#     try:
#         db.session.add(user)
#         db.session.commit()
#     except Exception:
#         db.session.rollback()
#         return False, "email_exists", None
#     return True, None, user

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

@auth_bp.post("/login")
def login():
    data = request.get_json()
    email = data.get("email")
    password = data.get("password")
    
    if not email or not password:
        return jsonify({"error": "email and password are required"}), 400
    
    success, user_info, error_code = login_user(email, password)
    
    if not success and error_code == "invalid_credentials":
        return jsonify({"error": "Invalid credentials"}), 401
    return jsonify(user_info), 200

@auth_bp.get("/me")
@token_required
def get_current_user():
    user = User.query.get(g.user_id)
    if user is None:
        return jsonify({
            "error": "user_not_found"
        }), 404
    return jsonify({
        "id": user.id,
        "email": user.email,
        "created_at": user.created_at.isoformat()
    }), 200

@auth_bp.patch("/me")
@token_required
def update_current_user():
    data = request.get_json()
    if not data:
        return jsonify({
            "error": "Request body must be JSON"
        }), 400
        
    email = data.get("email")
    if email is None:
        return jsonify({
            "error": "Email is required"
        }), 400
    if not isinstance(email, str):
        return jsonify({
            "error": "type of email must be a string"
        }), 40

    user = User.query.get(g.user_id)
    if user is None:
        return jsonify({
            "error": "user_not_found"
        }), 404
    user.email = email
    db.session.commit()
    
    return jsonify({
        "id": user.id,
        "email": user.email,
        "created_at": user.created_at.isoformat()
    }), 200
    
@auth_bp.get("/admin-ping")
@token_required
def get_is_admin():
    user = User.query.get(g.user_id)
    role = user.role
    if role != "admin":
        return jsonify({
            "message": "user is not an admin",
            "role": role
            }), 403
    return jsonify({
        "message": "user is an admin", 
        "role": role
        }), 200

@auth_bp.get("/debug-password")
def debug_password():
    print(login_user("testuser@example.com", "abcdefgh"))
    print(login_user("testuser@example.com", "wrongpassword"))
    return {"status": "ok"}