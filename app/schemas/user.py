from pydantic import BaseModel, EmailStr, ConfigDict
from uuid import UUID
from typing import Optional

class UserBase(BaseModel):
    email: EmailStr

class UserCreate(UserBase):
    password: str

class UserLogin(UserBase):
    password: str

class UserResponse(UserBase):
    id: UUID
    is_active: bool = True  # Defaulting to True as it's common in responses

    model_config = ConfigDict(from_attributes=True)
