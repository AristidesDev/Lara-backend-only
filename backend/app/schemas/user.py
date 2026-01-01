from pydantic import BaseModel, EmailStr
from datetime import datetime
from typing import Optional
from app.models.user import Role

class UserBase(BaseModel):
    username: str
    name: str
    email: EmailStr
    role: Role = Role.admin

class UserCreate(UserBase):
    password: str

class UserUpdate(BaseModel):
    username: Optional[str] = None
    name: Optional[str] = None
    email: Optional[EmailStr] = None
    role: Optional[Role] = None
    password: Optional[str] = None

class UserResponse(UserBase):
    id: int
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True
        exclude = {"password"}