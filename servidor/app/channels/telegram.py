import requests
from app.config import settings
import logging

logger = logging.getLogger(__name__)

def send_telegram(chat_id: str, text: str):
    if not settings.ENABLE_TELEGRAM:
        logger.info("Canal telegram deshabilitado")
        return
    try:
        url = f"https://api.telegram.org/bot{settings.TELEGRAM_BOT_TOKEN}/sendMessage"
        payload = {"chat_id": chat_id, "text": text}
        r = requests.post(url, json=payload, timeout=10)
        r.raise_for_status()
        logger.info(f"Telegram enviado a {chat_id}")
    except Exception as e:
        logger.error(f"Error en Telegram: {e}")
        raise