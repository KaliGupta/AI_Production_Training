from decimal import Decimal

from pydantic import (
    EmailStr,
    BaseModel,
    ConfigDict,
    Field
)


class OrderBase(BaseModel):

    order_reference: str = Field(
        min_length=2,
        max_length=100
    )

    order_amount: int 

    payment_method: str 

class OrderResponse(OrderBase):
    order_id: int

    model_config = ConfigDict(
        from_attributes=True
    )