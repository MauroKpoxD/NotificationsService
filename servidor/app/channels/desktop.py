from notifypy import Notify
import logging
from app.config import settings

logger = logging.getLogger(__name__)

def send_desktop(title: str, message: str, icon: str = None, sound: str = None):
    if not settings.ENABLE_DESKTOP:
        logger.info("Canal desktop deshabilitado")
        return
    try:
        n = Notify()
        n.title = title
        n.message = message
        if icon:
            n.icon = icon
        if sound:
            n.audio = sound
        n.send()
        logger.info(f"Desktop: {title}")
    except Exception as e:
        logger.error(f"Error en desktop: {e}")
        raise