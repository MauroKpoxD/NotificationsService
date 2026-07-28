import json
import logging
from apscheduler.schedulers.background import BackgroundScheduler
from apscheduler.triggers.cron import CronTrigger
from app.tasks import enqueue_notification

logger = logging.getLogger(__name__)
scheduler = BackgroundScheduler()

def load_scheduled_tasks():
    try:
        with open("scheduled_tasks.json", "r") as f:
            config = json.load(f)
            for task in config.get("tasks", []):
                task_id = task["id"]
                trigger = task["trigger"]
                if trigger["type"] == "cron":
                    cron_args = trigger["args"]
                    request_data = task["request_data"]
                    scheduler.add_job(
                        lambda data=request_data: enqueue_notification(data),
                        trigger=CronTrigger(**cron_args),
                        id=task_id,
                        replace_existing=True
                    )
                    logger.info(f"Tarea programada: {task_id} con cron {cron_args}")
    except Exception as e:
        logger.error(f"Error cargando tareas programadas: {e}")

def start_scheduler():
    load_scheduled_tasks()
    scheduler.start()
    logger.info("Scheduler iniciado")
