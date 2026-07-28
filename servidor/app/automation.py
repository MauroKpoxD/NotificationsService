import os
import logging
from datetime import datetime, timedelta
from apscheduler.schedulers.background import BackgroundScheduler

logger = logging.getLogger(__name__)
cleanup_scheduler = BackgroundScheduler()

def clean_old_logs(log_dir="logs", days=7):
    try:
        now = datetime.now()
        for filename in os.listdir(log_dir):
            filepath = os.path.join(log_dir, filename)
            if os.path.isfile(filepath):
                mtime = datetime.fromtimestamp(os.path.getmtime(filepath))
                if (now - mtime) > timedelta(days=days):
                    os.remove(filepath)
                    logger.info(f"Log antiguo eliminado: {filepath}")
    except Exception as e:
        logger.error(f"Error limpiando logs: {e}")

def start_cleanup_scheduler():
    cleanup_scheduler.add_job(clean_old_logs, 'interval', hours=24)
    cleanup_scheduler.start()
    logger.info("Cleanup scheduler iniciado")