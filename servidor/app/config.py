import os
from dotenv import load_dotenv

load_dotenv()

class Settings:
    API_KEY = os.getenv("API_KEY", "cambiar_por_defecto")
    ENCRYPTION_KEY = bytes.fromhex(os.getenv("ENCRYPTION_KEY", "00" * 32))
    REDIS_URL = os.getenv("REDIS_URL", "redis://localhost:6379/0")
    SMTP_HOST = os.getenv("SMTP_HOST")
    SMTP_PORT = int(os.getenv("SMTP_PORT", 587))
    SMTP_USER = os.getenv("SMTP_USER")
    SMTP_PASS = os.getenv("SMTP_PASS")
    TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
    TELEGRAM_CHAT_ID = os.getenv("TELEGRAM_CHAT_ID")
    SLACK_WEBHOOK_URL = os.getenv("SLACK_WEBHOOK_URL")
    LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")
    ENABLE_DESKTOP = os.getenv("ENABLE_DESKTOP", "true").lower() == "true"
    ENABLE_EMAIL = os.getenv("ENABLE_EMAIL", "true").lower() == "true"
    ENABLE_TELEGRAM = os.getenv("ENABLE_TELEGRAM", "true").lower() == "true"
    ENABLE_SLACK = os.getenv("ENABLE_SLACK", "true").lower() == "true"

settings = Settings()