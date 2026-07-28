from contextlib import asynccontextmanager
from fastapi import FastAPI, Depends
from fastapi.responses import JSONResponse
from app.auth import validate_api_key
from app.models import NotificationRequest
from app.tasks import enqueue_notification
from app.exceptions import register_exception_handlers
from app.scheduler import start_scheduler
from app.automation import start_cleanup_scheduler
import logging

logger = logging.getLogger(__name__)

@asynccontextmanager
async def lifespan(app: FastAPI):
    start_scheduler()
    start_cleanup_scheduler()
    logger.info("Servicio iniciado")
    yield
    logger.info("Servicio detenido")

app = FastAPI(title="Notification Service", version="2.0.0", lifespan=lifespan)
register_exception_handlers(app)

@app.get("/health")
async def health():
    return {"status": "ok"}

@app.post("/notify", status_code=202, dependencies=[Depends(validate_api_key)])
async def notify(request: NotificationRequest):
    task_id = enqueue_notification(request.model_dump())
    return JSONResponse(
        status_code=202,
        content={"status": "accepted", "task_id": task_id}
    )