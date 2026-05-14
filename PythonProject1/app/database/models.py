from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import String

from sqlalchemy import ForeignKey

from sqlalchemy.orm import relationship

from app.database.db import Base


class User(Base):

    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)

    username = Column(String, unique=True)

    email = Column(String, unique=True)

    hashed_password = Column(String)

    role = Column(
        String,
        default="user"
    )

class Order(Base):

    __tablename__ = "orders"

    id = Column(Integer, primary_key=True, index=True)

    customer_name = Column(String)

    phone = Column(String)

    address = Column(String)

    service_id = Column(
        Integer,
        ForeignKey("services.id")
    )

    comment = Column(String)

    status = Column(
        String,
        default="new"
    )

    service = relationship(
        "Service",
        back_populates="orders"
    )

class Service(Base):

    __tablename__ = "services"

    id = Column(Integer, primary_key=True, index=True)

    name = Column(String, unique=True)

    description = Column(String)

    price = Column(Integer)

    orders = relationship(
        "Order",
        back_populates="service"
    )