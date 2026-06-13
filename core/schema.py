from fastapi_users import models
from pydantic import BaseModel, EmailStr


class User(models.BaseUser):
    pass


class UserCreate(models.BaseUserCreate):
    password: str


class UserUpdate(models.BaseUserUpdate):
    pass


class UserDB(User, models.BaseUserDB):
    pass
