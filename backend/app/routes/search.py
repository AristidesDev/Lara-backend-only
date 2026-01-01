from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.car import Car
from app.meilisearch import get_index, create_index
from typing import Optional

router = APIRouter(prefix="/search", tags=["search"])

@router.post("/index")
def index_cars(db: Session = Depends(get_db)):
    """Index all cars in Meilisearch"""
    try:
        index = create_index()
        cars = db.query(Car).all()
        documents = []
        for car in cars:
            doc = {
                'id': car.id,
                'year': car.year,
                'make': car.make,
                'model': car.model,
                'vehicle': car.vehicle,
                'price': float(car.price) if car.price else None,
                'fuel_type': car.fuel_type,
                'transmission_type': car.transmission_type,
                'drive_type': car.drive_type,
            }
            documents.append(doc)
        index.add_documents(documents)
        return {"message": f"Indexed {len(documents)} cars"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/cars")
def search_cars(
    q: Optional[str] = None,
    make: Optional[str] = None,
    model: Optional[str] = None,
    year: Optional[int] = None,
    min_price: Optional[float] = None,
    max_price: Optional[float] = None,
    fuel_type: Optional[str] = None,
    transmission_type: Optional[str] = None,
    drive_type: Optional[str] = None,
    page: int = 1,
    size: int = 12
):
    """Search cars using Meilisearch"""
    try:
        index = get_index()
        filters = []
        if make:
            filters.append(f"make = '{make}'")
        if model:
            filters.append(f"model = '{model}'")
        if year:
            filters.append(f"year = {year}")
        if min_price is not None:
            filters.append(f"price >= {min_price}")
        if max_price is not None:
            filters.append(f"price <= {max_price}")
        if fuel_type:
            filters.append(f"fuel_type = '{fuel_type}'")
        if transmission_type:
            filters.append(f"transmission_type = '{transmission_type}'")
        if drive_type:
            filters.append(f"drive_type = '{drive_type}'")

        filter_str = " AND ".join(filters) if filters else None

        results = index.search(
            q=q or "",
            filter=filter_str,
            limit=size,
            offset=(page - 1) * size
        )

        return {
            "items": results['hits'],
            "total": results['estimatedTotalHits'],
            "page": page,
            "size": size,
            "pages": (results['estimatedTotalHits'] + size - 1) // size
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))