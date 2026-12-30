from decimal import Decimal

from pydantic import (
    EmailStr,
    BaseModel,
    ConfigDict,
    Field
)

from schemas.order_schema import OrderResponse


class CustomerBase(BaseModel):

    customer_name: str = Field(
        min_length=2,
        max_length=100
    )

    description: str = Field(
        min_length=10,
        max_length=100
    )

    status: str = Field(
        max_length=100
    )

class CustomerCreate(CustomerBase):
    pass

class CustomerResponse(CustomerBase):
    customer_id: int

    orders: list[OrderResponse] = Field(
        default_factory=list
    )
    model_config = ConfigDict(
        from_attributes=True
    )