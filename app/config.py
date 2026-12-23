# app/config.py
import os
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    APP_NAME: str = "API Service Template"
    # يقرأ من متغير البيئة، وإن لم يوجد يستخدم المسار المؤقت
    DATABASE_URL: str = os.getenv("DATABASE_URL", "sqlite:////tmp/app.db")
    API_KEY: str = os.getenv("API_KEY", "changeme")