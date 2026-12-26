from fastapi import FastAPI, HTTPException, Request, Response, status
from fastapi.exception_handlers import http_exception_handler
from sqlalchemy.exc import SQLAlchemyError

from apps.channels.domain.errors import NotFound, StaleVersion, ValidationError


class APIError(HTTPException):
    def __init__(self, message: str, status_code: int) -> None:
        super().__init__(detail=message, status_code=status_code)


class UnprocessableContentError(APIError):
    def __init__(self, message: str) -> None:
        super().__init__(message=message, status_code=status.HTTP_422_UNPROCESSABLE_CONTENT)


class NotFoundError(APIError):
    def __init__(self, message: str) -> None:
        super().__init__(message=message, status_code=status.HTTP_404_NOT_FOUND)


class ConflictError(APIError):
    def __init__(self, message: str) -> None:
        super().__init__(message=message, status_code=status.HTTP_409_CONFLICT)


class ServiceUnavailableError(APIError):
    def __init__(self, message: str) -> None:
        super().__init__(message=message, status_code=status.HTTP_503_SERVICE_UNAVAILABLE)


def register_error_handlers(app: FastAPI) -> None:
    @app.exception_handler(ValidationError)
    async def invalid(request: Request, error: ValidationError) -> Response:
        return await http_exception_handler(request, UnprocessableContentError(message=str(error)))

    @app.exception_handler(NotFound)
    async def missing(request: Request, error: NotFound) -> Response:
        return await http_exception_handler(
            request, NotFoundError(message="Channel or draft not found.")
        )

    @app.exception_handler(StaleVersion)
    async def conflict(request: Request, error: StaleVersion) -> Response:
        conflict = ConflictError(message="A newer version exists. Reopen it before saving.")
        return await http_exception_handler(request, conflict)

    @app.exception_handler(SQLAlchemyError)
    async def unavailable(request: Request, error: SQLAlchemyError) -> Response:
        unavailable = ServiceUnavailableError(
            message="Storage unavailable. Check the database and retry."
        )
        return await http_exception_handler(request, unavailable)
