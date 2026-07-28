from fastapi import Request, status
from fastapi.responses import JSONResponse
import logging

logger = logging.getLogger(__name__)

class NotifyException(Exception):
    def __init__(self, detail: str, status_code: int = 400):
        self.detail = detail
        self.status_code = status_code

class ChannelNotAvailableError(NotifyException):
    pass

class AuthenticationError(NotifyException):
    pass

def register_exception_handlers(app):
    @app.exception_handler(NotifyException)
    async def notify_exception_handler(request: Request, exc: NotifyException):
        logger.error(f"Error controlado: {exc.detail}")
        return JSONResponse(
            status_code=exc.status_code,
            content={"detail": exc.detail}
        )

    @app.exception_handler(Exception)
    async def generic_exception_handler(request: Request, exc: Exception):
        logger.error(f"Error interno no controlado: {exc}")
        return JSONResponse(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            content={"detail": "Error interno del servidor"}
        )