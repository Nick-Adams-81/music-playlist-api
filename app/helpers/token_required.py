from flask import g, jsonify, request, current_app
import jwt
from functools import wraps

def token_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        print("token required decorator running")
        auth_header = request.headers.get("Authorization", "")
        if not auth_header.startswith("Bearer "):
            return jsonify({"error": "auth token required"}), 401
        token = auth_header.split(" ", 1)[1]
        
        try:
            JWT_SECRET = current_app.config["JWT_SECRET"]
            payload = jwt.decode(token, JWT_SECRET, algorithms=["HS256"])
            print(f"decoded payload: {payload}")
        except jwt.ExpiredSignatureError:
            print("expired token")
            return jsonify({"error": "Token has expired. Please log in again"}), 401
        except jwt.InvalidTokenError:
            print("invalid token")
            return jsonify({"error": "Invalid token"}), 401

        g.user_id = int(payload.get("sub"))
        g.role = payload.get("role")
        print(f"Authenticated user: {g.user_id} with role: {g.role}")
        
        return f(*args, **kwargs)
    return decorated