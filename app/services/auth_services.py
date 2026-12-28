from app.models import User
from werkzeug.security import generate_password_hash, check_password_hash
import jwy
from flask import current_app
from app.extensions import db
from typing import Tuple, Dict, Optional

