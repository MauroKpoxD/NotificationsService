import requests
from app.config import settings
import logging

logger = logging.getLogger(__name__)

def send_slack(text: str):
    if not settings.ENABLE_SLACK:
        logger.info("Canal slack deshabilitado")
        return
    try:
        payload = {"text": text}
        r = requests.post(settings.SLACK_WEBHOOK_URL, json=payload, timeout=10)
        r.raise_for_status()
        logger.info("Slack enviado")
    except Exception as e:
        logger.error(f"Error en Slack: {e}")
        raise