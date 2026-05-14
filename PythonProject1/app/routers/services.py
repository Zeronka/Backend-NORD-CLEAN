from fastapi import APIRouter, Depends

from sqlalchemy.orm import Session

from app.database.db import get_db
from app.database.models import Service
from app.schemas.service import ServiceCreate

router = APIRouter(
    prefix="/services",
    tags=["Services"]
)


@router.post("/")
def create_service(
    service: ServiceCreate,
    db: Session = Depends(get_db)
):

    new_service = Service(
        name=service.name,
        description=service.description,
        price=service.price
    )

    db.add(new_service)
    db.commit()
    db.refresh(new_service)

    return {
        "message": "Service created",
        "id": new_service.id
    }


@router.get("/")
def get_services(db: Session = Depends(get_db)):

    return db.query(Service).all()