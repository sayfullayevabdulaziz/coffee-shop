from enum import Enum

from pydantic import BaseModel


class MessageResponse(BaseModel):
    detail: str


class TokenType(str, Enum):
    ACCESS = "access_token"
    REFRESH = "refresh_token"


class Token(BaseModel):
    access_token: str
    token_type: str
