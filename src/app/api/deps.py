from typing import Annotated, Any

import redis.asyncio as aioredis
from fastapi import Depends
from redis.asyncio import Redis
from sqlalchemy.ext.asyncio import AsyncSession

from src.app.core.config import settings
from src.app.core.db import async_get_db
from src.app.core.security import TokenType, oauth2_scheme, verify_token
from src.app.crud.user import crud_user
from src.app.exceptions import BadRequestException, ForbiddenException, UnauthorizedException


async def get_redis_client() -> Redis:
    redis = await aioredis.from_url(
        settings.REDIS_URL,  # f"redis://{settings.REDIS_HOST}:{settings.REDIS_PORT}",
        max_connections=10,
        encoding="utf8",
        decode_responses=True,
    )
    return redis


async def get_current_user(
    token: Annotated[str, Depends(oauth2_scheme)],
    db: Annotated[AsyncSession, Depends(async_get_db)],
) -> dict[str, Any] | None:
    user_id = await verify_token(token, TokenType.ACCESS)
    if user_id is None:
        raise UnauthorizedException("User not authenticated.")

    user = await crud_user.get(db=db, id=user_id)

    if user:
        if not user["is_verified"]:
            raise BadRequestException("Please, verify your account")
        return user

    raise UnauthorizedException("User not authenticated.")


async def get_current_superuser(
    current_user: Annotated[dict, Depends(get_current_user)],
) -> dict:
    if not current_user["is_superuser"]:
        raise ForbiddenException("You do not have enough privileges.")

    return current_user
