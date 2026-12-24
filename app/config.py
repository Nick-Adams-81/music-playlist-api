import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    DEBUG = False
    JWT_SECRET = os.getenv("JWT_SECRET")
    JWT_ACCESS_LIFETIME_SECONDS = 3600
    DATABASE_URL = os.getenv("DATABASE_URL")
    SQLALCHEMY_DATABASE_URI = DATABASE_URL or "sqlite:///dev.db"
    APP_MODE = os.getenv("APP_MODE", "dev")

class DevelopmentConfig(Config):
    DEBUG = True

class TestingConfig(Config):
    DEBUG = False

class ProductionConfig(Config):
    pass