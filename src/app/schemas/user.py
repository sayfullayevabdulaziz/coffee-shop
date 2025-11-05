import re
from datetime import datetime
from uuid import UUID

from pydantic import BaseModel, EmailStr, Field, field_validator


class BaseUserSchema(BaseModel):
    first_name: str = Field(..., min_length=1, max_length=100)
    last_name: str | None = Field(None, min_length=0, max_length=100)
    email: EmailStr = Field(..., min_length=1, max_length=255)
    is_active: bool = True
    is_verified: bool = False
    is_superuser: bool = False


class UserCreateSchema(BaseUserSchema):
    password: str = Field(..., min_length=8, max_length=255)

    @field_validator("password", mode="after")
    @classmethod
    def validate_password(cls, password: str):
        if not re.match(
            r"^(?=.*[A-Z])(?=.*[a-z])(?=.*\d)(?=.*[^A-Za-z0-9]).{8,}$", password
        ):
            raise ValueError(
                "Password must be at least 8 characters long and contain at least one uppercase letter,"
                "one lowercase letter, one number, and one special character."
            )
        return password


class UserUpdateSchema(BaseModel):
    first_name: str | None = Field(None, min_length=1, max_length=100)
    last_name: str | None = Field(None, min_length=0, max_length=100)
    email: EmailStr | None = Field(None, min_length=1, max_length=255)
    is_active: bool | None = Field(None)
    is_verified: bool | None = Field(None)
    is_superuser: bool | None = Field(None)


class UserReadSchema(BaseUserSchema):
    id: UUID
    created_at: datetime
    updated_at: datetime


class UserInternalSchema(BaseUserSchema):
    hashed_password: str


class UserRegisterSchema(BaseModel):
    first_name: str = Field(..., min_length=1, max_length=100)
    last_name: str | None = Field(None, min_length=0, max_length=100)
    email: EmailStr = Field(..., min_length=1, max_length=255)
    password: str = Field(..., min_length=8, max_length=255)

    @field_validator("password", mode="after")
    @classmethod
    def validate_password(cls, password: str):
        if not re.match(
            r"^(?=.*[A-Z])(?=.*[a-z])(?=.*\d)(?=.*[^A-Za-z0-9]).{8,}$", password
        ):
            raise ValueError(
                "Password must be at least 8 characters long and contain at least one uppercase letter,"
                "one lowercase letter, one number, and one special character."
            )
        return password
    

class UserMeSchema(BaseModel):
    first_name: str = Field(..., min_length=1, max_length=100)
    last_name: str | None = Field(None, min_length=0, max_length=100)
    email: EmailStr = Field(..., min_length=1, max_length=255)
    is_verified: bool = False