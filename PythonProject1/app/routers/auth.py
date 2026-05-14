from fastapi import APIRouter
from fastapi import Depends
from fastapi import HTTPException

from sqlalchemy import or_
from sqlalchemy.orm import Session

from app.database.db import get_db
from app.database.models import User

from app.schemas.user import UserCreate

from app.auth.hashing import verify_password
from app.auth.hashing import hash_password
from app.auth.jwt import create_access_token



router = APIRouter(
    prefix="/auth",
    tags=["Auth"]
)


@router.post("/register")
def register(user: UserCreate, db: Session = Depends(get_db)):

    hashed_pass = hash_password(user.password)

    new_user = User(
        username=user.username,
        email=user.email,
        hashed_password=hashed_pass
    )

    db.add(new_user)

    db.commit()

    db.refresh(new_user)

    return {
        "message": "User created",
        "user_id": new_user.id
    }


@router.post("/login")
def login(user: UserCreate, db: Session = Depends(get_db)):

    db_user = db.query(User).filter(
        or_(
            User.email == user.email,
            User.username == user.username
        )
    ).first()

    if not db_user:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    if not verify_password(
        user.password,
        db_user.hashed_password
    ):
        raise HTTPException(
            status_code=401,
            detail="Invalid password"
        )

    access_token = create_access_token(
        data={
            "sub": db_user.username,
            "role": db_user.role
        }
    )

    return {
        "access_token": access_token,
        "token_type": "bearer"
    }