import os
import json
import logging
import requests
from pathlib import Path
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app.models import Car, Image, User
from app.auth import get_password_hash
from app.models.user import Role

# Set up logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

# Ensure images directory exists
images_dir = Path('backend/uploads/images')
images_dir.mkdir(parents=True, exist_ok=True)

def parse_price(price_str):
    """Parse price string like '$ 69,999' to float."""
    if not price_str:
        return None
    cleaned = price_str.replace('$', '').replace(',', '').strip()
    try:
        return float(cleaned)
    except ValueError:
        logger.warning(f"Invalid price: {price_str}")
        return None

def parse_mileage(mileage_str):
    """Parse mileage string like '22,000 mi' to int."""
    if not mileage_str:
        return None
    cleaned = mileage_str.replace('mi', '').replace(',', '').strip()
    try:
        return int(cleaned)
    except ValueError:
        logger.warning(f"Invalid mileage: {mileage_str}")
        return None

def parse_float(value):
    """Parse string to float."""
    if not value:
        return None
    try:
        return float(value)
    except ValueError:
        logger.warning(f"Invalid float: {value}")
        return None

def parse_int(value):
    """Parse string to int."""
    if not value:
        return None
    try:
        return int(value)
    except ValueError:
        logger.warning(f"Invalid int: {value}")
        return None

def download_image(url, save_path):
    """Download image from URL and save to path."""
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        with open(save_path, 'wb') as f:
            f.write(response.content)
        return True
    except Exception as e:
        logger.error(f"Failed to download {url}: {e}")
        return False

def migrate_data():
    db: Session = SessionLocal()
    try:
        # Create super admin if not exists
        super_admin = db.query(User).filter(User.username == 'superadmin').first()
        if not super_admin:
            hashed_password = get_password_hash('admin123')
            super_admin = User(
                username='superadmin',
                name='Super Admin',
                email='admin@laraautosales.com',
                password=hashed_password,
                role=Role.super_admin
            )
            db.add(super_admin)
            db.commit()
            db.refresh(super_admin)
            logger.info("Super admin created")
        else:
            logger.info("Super admin already exists")

        # Process JSON files
        json_dir = Path('extracted/scraperCars')
        for i in range(1, 22):
            file_path = json_dir / f'cars1_{i}.json'
            if not file_path.exists():
                logger.warning(f"File {file_path} not found, skipping")
                continue

            logger.info(f"Processing {file_path}")
            with open(file_path, 'r', encoding='utf-8') as f:
                cars_data = json.load(f)

            for car_data in cars_data:
                # Validate essential fields
                if not car_data.get('Year') or not car_data.get('Make') or not car_data.get('Model'):
                    logger.warning(f"Skipping car due to missing essential fields: {car_data.get('titulo', 'Unknown')}")
                    continue

                # Map and create Car
                car = Car(
                    year=parse_int(car_data.get('Year')),
                    make=car_data.get('Make'),
                    model=car_data.get('Model'),
                    vehicle=car_data.get('Vehicule'),
                    seats=parse_int(car_data.get('Seats')),
                    doors=parse_int(car_data.get('Doors')),
                    drive_type=car_data.get('Drive Type'),
                    transmission_type=car_data.get('Transmission Type'),
                    fuel_type=car_data.get('Fuel Type'),
                    fuel_capacity_l=parse_float(car_data.get('Fuel Capacity (l)')),
                    engine_cylinders=parse_int(car_data.get('Engine Cylinders')),
                    engine_max_power_hp=parse_int(car_data.get('Engine Max Power (HP)')),
                    price=parse_price(car_data.get('titulo_auto')),
                    created_by=super_admin.id
                )

                db.add(car)
                db.commit()
                db.refresh(car)
                logger.info(f"Car created: {car.vehicle} (ID: {car.id})")

                # Process images
                images = car_data.get('galeria_imagenes', [])
                for idx, img_url in enumerate(images):
                    # Extract filename from URL
                    filename = img_url.split('/')[-1]
                    if not filename:
                        filename = f"{car.id}_{idx}.jpg"
                    save_path = images_dir / filename

                    if download_image(img_url, save_path):
                        image = Image(
                            car_id=car.id,
                            url=f"uploads/images/{filename}",
                            alt_text=f"Image {idx+1} for {car.vehicle}",
                            is_main=(idx == 0)
                        )
                        db.add(image)
                        logger.info(f"Image saved: {filename}")
                    else:
                        logger.warning(f"Failed to save image {idx} for car {car.id}")

                db.commit()
                logger.info(f"Processed {len(images)} images for car {car.id}")

        logger.info("Data migration completed successfully")

    except Exception as e:
        logger.error(f"Error during migration: {e}")
        db.rollback()
        raise
    finally:
        db.close()

if __name__ == "__main__":
    migrate_data()