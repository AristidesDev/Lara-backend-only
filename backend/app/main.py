from fastapi import FastAPI
from fastapi_pagination import add_pagination
from app.database import engine
from app.models import Base
from app.routes import auth, cars, admins, images, testimonials, search

# Create tables
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Lara Auto Sales API", version="1.0.0")

# Include routers
app.include_router(auth.router)
app.include_router(cars.router)
app.include_router(admins.router)
app.include_router(images.router)
app.include_router(testimonials.router)
app.include_router(search.router)

# Add pagination
add_pagination(app)

@app.get("/")
def read_root():
    return {"message": "Welcome to Lara Auto Sales API"}

@app.get("/health")
def health_check():
    return {"status": "healthy"}