from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class ImageBase(BaseModel):
    car_id: int
    url: str
    alt_text: Optional[str] = None
    is_main: bool = False

class ImageCreate(ImageBase):
    pass

class ImageUpdate(BaseModel):
    url: Optional[str] = None
    alt_text: Optional[str] = None
    is_main: Optional[bool] = None

class ImageResponse(ImageBase):
    id: int
    created_at: datetime

    class Config:
        from_attributes = True