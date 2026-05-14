from fastapi import APIRouter
from fastapi import Depends

from sqlalchemy.orm import Session

from app.database.db import get_db

from app.database.models import Order
from app.database.models import Service

from app.schemas.order import OrderCreate
from app.schemas.order import OrderStatusUpdate

from app.auth.jwt import admin_required

router = APIRouter(
    prefix="/orders",
    tags=["Orders"]
)


@router.post("/")
def create_order(
    order: OrderCreate,
    db: Session = Depends(get_db)
):

    service = db.query(Service).filter(
        Service.id == order.service_id
    ).first()

    if not service:
        return {
            "message": "Service not found"
        }

    new_order = Order(
        customer_name=order.customer_name,
        phone=order.phone,
        address=order.address,
        service_id=service.id,
        comment=order.comment
    )

    db.add(new_order)
    db.commit()
    db.refresh(new_order)

    return {
        "message": "Order created",
        "order_id": new_order.id
    }

@router.get("/")
def get_orders(
    db: Session = Depends(get_db)
):

    orders = db.query(Order).all()

    result = []

    for order in orders:

        result.append({

            "id": order.id,

            "customer_name": order.customer_name,

            "phone": order.phone,

            "address": order.address,

            "comment": order.comment,

            "status": order.status,

            "service": {
                "id": order.service.id,
                "name": order.service.name,
                "price": order.service.price
            }
        })

    return result

@router.get("/{order_id}")
def get_order(
    order_id: int,
    db: Session = Depends(get_db)
):

    order = db.query(Order).filter(
        Order.id == order_id
    ).first()

    if not order:
        return {
            "message": "Order not found"
        }

    return order

@router.patch("/{order_id}/status")
def update_order_status(
    order_id: int,
    status_data: OrderStatusUpdate,
    db: Session = Depends(get_db)
):

    order = db.query(Order).filter(
        Order.id == order_id
    ).first()

    if not order:
        return {
            "message": "Order not found"
        }

    order.status = status_data.status

    db.commit()

    return {
        "message": "Status updated"
    }

@router.delete("/{order_id}")
def delete_order(
    order_id: int,
    db: Session = Depends(get_db),
    current_user: dict = Depends(admin_required)
):

    order = db.query(Order).filter(
        Order.id == order_id
    ).first()

    if not order:
        return {
            "message": "Order not found"
        }

    db.delete(order)

    db.commit()

    return {
        "message": "Order deleted"
    }