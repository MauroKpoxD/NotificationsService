import uuid
from datetime import datetime, timezone
from redis import Redis
from rq import Queue, Retry
from app.config import settings
from app.channels import desktop, email, telegram, slack
from app.models import ChannelEnum
import logging

logger = logging.getLogger(__name__)

redis_conn = Redis.from_url(settings.REDIS_URL)
queue = Queue('notificaciones', connection=redis_conn)

def enqueue_notification(data: dict) -> str:
    task_id = str(uuid.uuid4())
    job = queue.enqueue(
        process_notification,
        data,
        job_id=task_id,
        retry=Retry(max=3, interval=[10, 30, 60]),
        result_ttl=86400
    )
    return task_id

def process_notification(data: dict):
    channels = data.get('channels', ['desktop'])
    title = data['title']
    message = data['message']
    icon = data.get('icon')
    sound = data.get('sound')
    recipient = data.get('recipient')

    results = {}
    for ch in channels:
        try:
            if ch == ChannelEnum.desktop.value:
                desktop.send_desktop(title, message, icon, sound)
            elif ch == ChannelEnum.email.value:
                if recipient:
                    email.send_email(recipient, title, message)
                else:
                    logger.warning("Email solicitado sin destinatario")
            elif ch == ChannelEnum.telegram.value:
                telegram.send_telegram(settings.TELEGRAM_CHAT_ID, message)
            elif ch == ChannelEnum.slack.value:
                slack.send_slack(message)
            results[ch] = "ok"
        except Exception as e:
            logger.error(f"Fallo canal {ch}: {e}")
            results[ch] = str(e)
    return {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "results": results
    }