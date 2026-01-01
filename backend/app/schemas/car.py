from pydantic import BaseModel
from datetime import datetime
from typing import Optional, List
from decimal import Decimal

class CarBase(BaseModel):
    year: Optional[int] = None
    make: Optional[str] = None
    model: Optional[str] = None
    vehicle: Optional[str] = None
    seats: Optional[int] = None
    doors: Optional[int] = None
    drive_type: Optional[str] = None
    transmission_type: Optional[str] = None
    fuel_type: Optional[str] = None
    fuel_economy_highway_l100km: Optional[float] = None
    fuel_economy_mixed_l100km: Optional[float] = None
    fuel_economy_city_l100km: Optional[float] = None
    fuel_capacity_l: Optional[float] = None
    weight_kg: Optional[float] = None
    length_mm: Optional[int] = None
    width_mm: Optional[int] = None
    height_mm: Optional[int] = None
    wheelbase_mm: Optional[int] = None
    acceleration_0_62_mph: Optional[float] = None
    top_speed_kph: Optional[int] = None
    engine_displacement_cc: Optional[int] = None
    fuel_economy_highway_mpg: Optional[float] = None
    fuel_economy_city_mpg: Optional[float] = None
    fuel_economy_mixed_mpg: Optional[float] = None
    fuel_capacity_g: Optional[float] = None
    weight_lbs: Optional[float] = None
    length_in: Optional[float] = None
    width_in: Optional[float] = None
    height_in: Optional[float] = None
    wheelbase_in: Optional[float] = None
    top_speed_mph: Optional[int] = None
    engine_displacement_ci: Optional[float] = None
    engine_location: Optional[str] = None
    engine_type: Optional[str] = None
    engine_l: Optional[float] = None
    engine_cylinders: Optional[int] = None
    engine_valves: Optional[int] = None
    engine_valves_per_cyl: Optional[int] = None
    engine_max_power_hp: Optional[int] = None
    engine_max_power_kw: Optional[int] = None
    engine_max_power_ps: Optional[int] = None
    engine_max_power_rpm: Optional[int] = None
    engine_max_torque_nm: Optional[int] = None
    engine_max_torque_lb_ft: Optional[int] = None
    engine_max_torque_kgf_m: Optional[float] = None
    engine_max_torque_rpm: Optional[int] = None
    engine_bore_mm: Optional[float] = None
    engine_stroke_mm: Optional[float] = None
    engine_compression_ratio: Optional[float] = None
    country: Optional[str] = None
    price: Optional[Decimal] = None

class CarCreate(CarBase):
    pass

class CarUpdate(CarBase):
    pass

class CarResponse(CarBase):
    id: int
    created_by: int
    created_at: datetime
    updated_at: datetime
    images: Optional[List["ImageResponse"]] = None

    class Config:
        from_attributes = True

from app.schemas.image import ImageResponse