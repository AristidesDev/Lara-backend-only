from pydantic import BaseModel, EmailStr
from datetime import datetime
from typing import Optional

class TestimonialBase(BaseModel):
    name: str
    email: Optional[EmailStr] = None
    message: str
    rating: int

class TestimonialCreate(TestimonialBase):
    pass

class TestimonialUpdate(BaseModel):
    name: Optional[str] = None
    email: Optional[EmailStr] = None
    message: Optional[str] = None
    rating: Optional[int] = None

class TestimonialResponse(TestimonialBase):
    id: int
    created_at: datetime

    class Config:
        from_attributes = True