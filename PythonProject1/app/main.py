from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from app.routers import auth
from app.routers import users
from app.routers import orders
from app.routers import services

from app.database.db import engine
from app.database.models import Base

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="NORD CLEAN API"
)


origins = [
    "http://127.0.0.1:5500",
    "http://localhost:5500"
]

app.include_router(auth.router)
app.include_router(users.router)
app.include_router(orders.router)
app.include_router(services.router)

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)



class ContactRequest(BaseModel):
    name: str
    phone: str
    service: str
    comment: str | None = None

@app.post("/api/contact")
async def create_contact(data: ContactRequest):

    print(data)

    return {
        "success": True,
        "message": "Заявка отправлена"
    }