from typing import Annotated
from uuid import UUID

from fastapi import APIRouter, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession

from src.app.api.deps import get_current_superuser, get_current_user
from src.app.core.db import async_get_db
from src.app.core.schema import MessageResponse
from src.app.crud.user import crud_user
from src.app.exceptions import BadRequestException, NotFoundException
from src.app.schemas.user import UserMeSchema, UserReadSchema, UserUpdateSchema

router = APIRouter(prefix="/user", tags=["User"])


@router.get("/me", response_model=UserMeSchema)
async def get_me(
    user: Annotated[UserMeSchema, Depends(get_current_user)],
):
    return user


@router.get("/list/", dependencies=[Depends(get_current_superuser)])
async def get_users(
    db: Annotated[AsyncSession, Depends(async_get_db)],
):
    users = await crud_user.get_multi(db=db)
    return users


@router.get(
    "/{user_id}",
    dependencies=[Depends(get_current_superuser)],
    response_model=UserReadSchema,
)
async def get_user(
    user_id: UUID,
    db: Annotated[AsyncSession, Depends(async_get_db)],
):
    if not await crud_user.exists(db=db, id=user_id):
        raise NotFoundException("User not found")

    user = await crud_user.get(db=db, id=user_id)
    return user


@router.patch(
    "/{user_id}", 
    dependencies=[Depends(get_current_superuser)],
    response_model=MessageResponse,
)
async def update_user(
    user_id: UUID,
    payload: UserUpdateSchema,
    db: Annotated[AsyncSession, Depends(async_get_db)],
):
    if payload.email and await crud_user.exists(db=db, email=payload.email):
        raise BadRequestException(f"{payload.email} already exists")

    if not await crud_user.exists(db=db, id=user_id):
        raise NotFoundException("User not found")

    await crud_user.update(db=db, object=payload, id=user_id)

    return MessageResponse(detail="User updated successfully")


@router.delete(
    "/{user_id}",
    dependencies=[Depends(get_current_superuser)],
    status_code=status.HTTP_204_NO_CONTENT
)
async def delete_user(
    user_id: UUID,
    db: Annotated[AsyncSession, Depends(async_get_db)],
):
    if not await crud_user.exists(db=db, id=user_id):
        raise NotFoundException("User not found")
    
    await crud_user.db_delete(db=db, id=user_id)
