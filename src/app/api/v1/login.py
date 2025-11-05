from datetime import UTC, datetime, timedelta
from typing import Annotated, Any, Literal

from fastapi import APIRouter, Body, Depends, Path, Request, Response
from fastapi.security import OAuth2PasswordRequestForm
from pydantic import EmailStr
from pyotp import TOTP
from redis.asyncio import Redis
from sqlalchemy.ext.asyncio import AsyncSession

from src.app.api.deps import get_redis_client
from src.app.core.config import settings
from src.app.core.db import async_get_db
from src.app.core.schema import Token, TokenType
from src.app.core.security import (
    ACCESS_TOKEN_EXPIRE_MINUTES,
    authenticate_user,
    create_access_token,
    create_refresh_token,
    get_password_hash,
    verify_token,
)
from src.app.crud.user import crud_user
from src.app.exceptions import (
    BadRequestException,
    NotFoundException,
    UnauthorizedException,
)
from src.app.schemas.user import UserInternalSchema, UserReadSchema, UserRegisterSchema
from src.app.utils.token import add_token_to_redis

router = APIRouter(prefix="/auth", tags=["Auth"])


@router.post("/login", response_model=Token)
async def login_for_access_token(
    response: Response,
    form_data: Annotated[OAuth2PasswordRequestForm, Depends()],
    db: Annotated[AsyncSession, Depends(async_get_db)],
    redis_client: Annotated[Redis, Depends(get_redis_client)],
):
    user: dict[str, Any] | Literal[False] = await authenticate_user(
        email=form_data.username, password=form_data.password, db=db
    )
    if not user:
        raise UnauthorizedException("Wrong email or password")
    elif not user["is_active"]:
        raise BadRequestException("User is not active")

    access_token_expires = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = await create_access_token(
        data={"sub": str(user["id"])}, expires_delta=access_token_expires
    )
    await add_token_to_redis(
        redis_client,
        user["id"],
        access_token,
        TokenType.ACCESS,
        settings.ACCESS_TOKEN_EXPIRE_MINUTES,
    )

    refresh_token = await create_refresh_token(data={"sub": str(user["id"])})
    max_age = settings.REFRESH_TOKEN_EXPIRE_DAYS * 24 * 60 * 60

    response.set_cookie(
        key="refresh_token",
        value=refresh_token,
        httponly=True,
        secure=True,
        samesite="lax",
        max_age=max_age,
    )

    return Token(access_token=access_token, token_type="bearer")


@router.post("/signup")
async def signup_for_access_token(
    user_data: UserRegisterSchema,
    db: Annotated[AsyncSession, Depends(async_get_db)],
):
    # Check if user already exists
    if await crud_user.exists(db=db, email=user_data.email):
        raise BadRequestException("User already exists")

    # Convert from Pydantic model to dict
    user_model_dump = user_data.model_dump()
    user_model_dump["hashed_password"] = get_password_hash(
        password=user_model_dump["password"]
    )
    del user_model_dump["password"]

    register_data = UserInternalSchema(**user_model_dump)

    # Create user
    await crud_user.create(
        db=db,
        object=register_data,
        schema_to_select=UserReadSchema,
        return_as_model=True,
    )

    # Generate OTP code
    otp = TOTP(settings.TOTP_SECRET_KEY)
    otp_code = otp.now()

    return {"detail": "User registered successfully", "code": otp_code}


@router.post("/refresh", response_model=Token)
async def refresh_access_token(
    request: Request,
    db: Annotated[AsyncSession, Depends(async_get_db)],
    redis_client: Annotated[Redis, Depends(get_redis_client)],
) -> dict[str, str]:
    refresh_token = request.cookies.get("refresh_token")
    if not refresh_token:
        raise UnauthorizedException("Refresh token missing")

    user_id = await verify_token(refresh_token, TokenType.REFRESH, db)
    if not user_id:
        raise UnauthorizedException("Invalid refresh token")

    access_token_expires = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    new_access_token = await create_access_token(
        data={"sub": str(user_id)}, expires_delta=access_token_expires
    )
    await add_token_to_redis(
        redis_client,
        user_id,
        new_access_token,
        TokenType.ACCESS,
        settings.ACCESS_TOKEN_EXPIRE_MINUTES,
    )

    return Token(access_token=new_access_token, token_type="bearer")


@router.post("/verify")
async def verify_user(
    response: Response,
    email: Annotated[EmailStr, Body(..., embed=True, description="Email")],
    code: Annotated[
        str, Body(..., min_length=6, max_length=6, embed=True, description="OTP code")
    ],
    db: Annotated[AsyncSession, Depends(async_get_db)],
    redis_client: Annotated[Redis, Depends(get_redis_client)],
):
    otp = TOTP(settings.TOTP_SECRET_KEY)
    if not otp.verify(code):
        raise BadRequestException("OTP code: invalid or expired")

    user = await crud_user.get(db=db, email=email)
    if not user:
        raise NotFoundException("User not found")

    # Verify user
    await crud_user.update(db=db, object={"is_verified": True}, id=user["id"])

    # Create access and refresh tokens
    access_token_expires = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = await create_access_token(
        data={"sub": str(user["id"])}, expires_delta=access_token_expires
    )
    await add_token_to_redis(
        redis_client,
        user["id"],
        access_token,
        TokenType.ACCESS,
        settings.ACCESS_TOKEN_EXPIRE_MINUTES,
    )

    refresh_token = await create_refresh_token(data={"sub": str(user["id"])})
    max_age = settings.REFRESH_TOKEN_EXPIRE_DAYS * 24 * 60 * 60

    response.set_cookie(
        key="refresh_token",
        value=refresh_token,
        httponly=True,
        secure=True,
        samesite="lax",
        max_age=max_age,
    )

    return Token(access_token=access_token, token_type="bearer")
