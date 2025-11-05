from http import HTTPStatus
from typing import Union

from fastapi import HTTPException, status


class CustomException(HTTPException):
    def __init__(
        self,
        status_code: int = status.HTTP_500_INTERNAL_SERVER_ERROR,
        detail: Union[str, None] = None,
    ):
        if not detail:  # pragma: no cover
            detail = HTTPStatus(status_code).description
        super().__init__(status_code=status_code, detail=detail)


class BadRequestException(CustomException):
    def __init__(self, detail: Union[str, None] = None):
        super().__init__(
            status_code=status.HTTP_400_BAD_REQUEST, detail=detail
        )  # pragma: no cover


class NotFoundException(CustomException):
    def __init__(self, detail: Union[str, None] = None):
        super().__init__(
            status_code=status.HTTP_404_NOT_FOUND, detail=detail
        )  # pragma: no cover


class ForbiddenException(CustomException):
    def __init__(self, detail: Union[str, None] = None):
        super().__init__(
            status_code=status.HTTP_403_FORBIDDEN, detail=detail
        )  # pragma: no cover


class UnauthorizedException(CustomException):
    def __init__(self, detail: Union[str, None] = None):
        super().__init__(
            status_code=status.HTTP_401_UNAUTHORIZED, detail=detail
        )  # pragma: no cover


class UnprocessableEntityException(CustomException):
    def __init__(self, detail: Union[str, None] = None):
        super().__init__(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY, detail=detail
        )  # pragma: no cover


class DuplicateValueException(CustomException):
    def __init__(self, detail: Union[str, None] = None):
        super().__init__(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY, detail=detail
        )


class RateLimitException(CustomException):
    def __init__(self, detail: Union[str, None] = None):
        super().__init__(
            status_code=status.HTTP_429_TOO_MANY_REQUESTS, detail=detail
        )  # pragma: no cover


class CacheIdentificationInferenceError(Exception):
    def __init__(
        self, message: str = "Could not infer id for resource being cached."
    ) -> None:
        self.message = message
        super().__init__(self.message)


class InvalidRequestError(Exception):
    def __init__(self, message: str = "Type of request not supported.") -> None:
        self.message = message
        super().__init__(self.message)


class MissingClientError(Exception):
    def __init__(self, message: str = "Client is None.") -> None:
        self.message = message
        super().__init__(self.message)


class LargeFileException(CustomException):
    def __init__(self, detail: str | None = None):
        super().__init__(
            status_code=status.HTTP_413_REQUEST_ENTITY_TOO_LARGE, detail=detail
        )

class UniqueViolationException(CustomException):
    def __init__(self, detail: str | None = None):
        super().__init__(
            status_code=status.HTTP_409_CONFLICT, detail=detail
        )
