from fastapi import APIRouter, Depends, HTTPException, UploadFile, File
from sqlalchemy.orm import Session
from typing import List
from fastapi_pagination import Page, paginate
import os
import shutil
from app.database import get_db
from app.models import Image, Car, User
from app.schemas import ImageCreate, ImageUpdate, ImageResponse
from app.auth import get_current_admin

UPLOAD_DIR = "uploads/images"

router = APIRouter(prefix="/images", tags=["images"])

@router.get("/", response_model=Page[ImageResponse])
def get_images(
    db: Session = Depends(get_db),
    car_id: int = None
):
    query = db.query(Image)
    if car_id:
        query = query.filter(Image.car_id == car_id)
    return paginate(query.all())

@router.post("/upload", response_model=List[ImageResponse])
def upload_images(
    files: List[UploadFile] = File(...),
    car_id: int = None,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_admin)
):
    if not car_id:
        raise HTTPException(status_code=400, detail="car_id is required")

    # Check if car exists
    car = db.query(Car).filter(Car.id == car_id).first()
    if not car:
        raise HTTPException(status_code=404, detail="Car not found")

    uploaded_images = []
    for file in files:
        if not file.content_type.startswith("image/"):
            raise HTTPException(status_code=400, detail="File must be an image")

        # Create upload directory if it doesn't exist
        os.makedirs(UPLOAD_DIR, exist_ok=True)

        file_path = f"{UPLOAD_DIR}/{file.filename}"
        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)

        db_image = Image(car_id=car_id, url=file_path, alt_text=file.filename)
        db.add(db_image)
        db.commit()
        db.refresh(db_image)
        uploaded_images.append(db_image)

    return uploaded_images

@router.get("/{image_id}", response_model=ImageResponse)
def get_image(image_id: int, db: Session = Depends(get_db)):
    image = db.query(Image).filter(Image.id == image_id).first()
    if not image:
        raise HTTPException(status_code=404, detail="Image not found")
    return image

@router.put("/{image_id}", response_model=ImageResponse)
def update_image(
    image_id: int,
    image_update: ImageUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_admin)
):
    image = db.query(Image).filter(Image.id == image_id).first()
    if not image:
        raise HTTPException(status_code=404, detail="Image not found")

    for key, value in image_update.dict(exclude_unset=True).items():
        setattr(image, key, value)

    db.commit()
    db.refresh(image)
    return image

@router.delete("/{image_id}")
def delete_image(
    image_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_admin)
):
    image = db.query(Image).filter(Image.id == image_id).first()
    if not image:
        raise HTTPException(status_code=404, detail="Image not found")

    # Remove file from filesystem
    if os.path.exists(image.url):
        os.remove(image.url)

    db.delete(image)
    db.commit()
    return {"message": "Image deleted successfully"}