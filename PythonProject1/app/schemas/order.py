from pydantic import BaseModel


class OrderCreate(BaseModel):

    customer_name: str

    phone: str

    address: str

    service_id: int

    comment: str

class OrderStatusUpdate(BaseModel):

    status: str