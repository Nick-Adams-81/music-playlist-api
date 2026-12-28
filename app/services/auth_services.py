from app.models import User
from werkzeug.security import generate_password_hash, check_password_hash
import jwt
from flask import current_app
from app.extensions import db
from typing import Tuple, Dict, Optional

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