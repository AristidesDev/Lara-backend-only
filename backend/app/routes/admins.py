from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from fastapi_pagination import Page, paginate
from app.database import get_db
from app.models import User
from app.schemas import UserCreate, UserUpdate, UserResponse
from app.auth import get_current_super_admin, get_current_admin, get_password_hash

router = APIRouter(prefix="/admins", tags=["admins"])

@router.get("/", response_model=Page[UserResponse])
def get_admins(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_admin)
):
    admins = db.query(User).filter(User.role.in_(["admin", "super_admin"])).all()
    return paginate(admins)

@router.post("/", response_model=UserResponse)
def create_admin(
    user: UserCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_super_admin)
):
    # Check if username or email already exists
    existing_user = db.query(User).filter(
        (User.username == user.username) | (User.email == user.email)
    ).first()
    if existing_user:
        raise HTTPException(status_code=400, detail="Username or email already registered")

    hashed_password = get_password_hash(user.password)
    db_user = User(**user.dict(exclude={"password"}), password=hashed_password)
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

@router.get("/{user_id}", response_model=UserResponse)
def get_admin(
    user_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_admin)
):
    user = db.query(User).filter(User.id == user_id, User.role.in_(["admin", "super_admin"])).first()
    if not user:
        raise HTTPException(status_code=404, detail="Admin not found")
    return user

@router.put("/{user_id}", response_model=UserResponse)
def update_admin(
    user_id: int,
    user_update: UserUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_super_admin)
):
    user = db.query(User).filter(User.id == user_id, User.role.in_(["admin", "super_admin"])).first()
    if not user:
        raise HTTPException(status_code=404, detail="Admin not found")

    update_data = user_update.dict(exclude_unset=True)
    if "password" in update_data:
        update_data["password"] = get_password_hash(update_data["password"])

    for key, value in update_data.items():
        setattr(user, key, value)

    db.commit()
    db.refresh(user)
    return user

@router.delete("/{user_id}")
def delete_admin(
    user_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_super_admin)
):
    user = db.query(User).filter(User.id == user_id, User.role.in_(["admin", "super_admin"])).first()
    if not user:
        raise HTTPException(status_code=404, detail="Admin not found")

    # Prevent deleting super admin
    if user.role == "super_admin":
        raise HTTPException(status_code=403, detail="Cannot delete super admin")

    db.delete(user)
    db.commit()
    return {"message": "Admin deleted successfully"}