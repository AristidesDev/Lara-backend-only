from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from sqlalchemy import or_, and_
from typing import List, Optional
from fastapi_pagination import Page, paginate
from app.database import get_db
from app.models import Car, User
from app.schemas import CarCreate, CarUpdate, CarResponse
from app.auth import get_current_admin

router = APIRouter(prefix="/cars", tags=["cars"])

@router.get("/", response_model=Page[CarResponse])
def get_cars(
    db: Session = Depends(get_db),
    year: Optional[int] = Query(None),
    make: Optional[str] = Query(None),
    model: Optional[str] = Query(None),
    min_price: Optional[float] = Query(None),
    max_price: Optional[float] = Query(None),
    fuel_type: Optional[str] = Query(None),
    transmission_type: Optional[str] = Query(None),
    drive_type: Optional[str] = Query(None),
    search: Optional[str] = Query(None),
):
    query = db.query(Car)

    if year:
        query = query.filter(Car.year == year)
    if make:
        query = query.filter(Car.make.ilike(f"%{make}%"))
    if model:
        query = query.filter(Car.model.ilike(f"%{model}%"))
    if min_price:
        query = query.filter(Car.price >= min_price)
    if max_price:
        query = query.filter(Car.price <= max_price)
    if fuel_type:
        query = query.filter(Car.fuel_type.ilike(f"%{fuel_type}%"))
    if transmission_type:
        query = query.filter(Car.transmission_type.ilike(f"%{transmission_type}%"))
    if drive_type:
        query = query.filter(Car.drive_type.ilike(f"%{drive_type}%"))
    if search:
        query = query.filter(
            or_(
                Car.make.ilike(f"%{search}%"),
                Car.model.ilike(f"%{search}%"),
                Car.vehicle.ilike(f"%{search}%"),
                Car.country.ilike(f"%{search}%"),
            )
        )

    return paginate(query.all())

@router.post("/", response_model=CarResponse)
def create_car(
    car: CarCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_admin)
):
    db_car = Car(**car.dict(), created_by=current_user.id)
    db.add(db_car)
    db.commit()
    db.refresh(db_car)
    return db_car

@router.get("/{car_id}", response_model=CarResponse)
def get_car(car_id: int, db: Session = Depends(get_db)):
    car = db.query(Car).filter(Car.id == car_id).first()
    if not car:
        raise HTTPException(status_code=404, detail="Car not found")
    return car

@router.put("/{car_id}", response_model=CarResponse)
def update_car(
    car_id: int,
    car_update: CarUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_admin)
):
    car = db.query(Car).filter(Car.id == car_id).first()
    if not car:
        raise HTTPException(status_code=404, detail="Car not found")

    for key, value in car_update.dict(exclude_unset=True).items():
        setattr(car, key, value)

    db.commit()
    db.refresh(car)
    return car

@router.delete("/{car_id}")
def delete_car(
    car_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_admin)
):
    car = db.query(Car).filter(Car.id == car_id).first()
    if not car:
        raise HTTPException(status_code=404, detail="Car not found")

    db.delete(car)
    db.commit()
    return {"message": "Car deleted successfully"}