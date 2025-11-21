from itertools import count

from pydantic import BaseModel, Field

_id_counter = count(1)


class Customer(BaseModel):
    customer_id: int = Field(default_factory=lambda: next(_id_counter))
    first_name: str = Field(min_length=3)
    last_name: str


class UpdateCustomer(BaseModel):
    first_name: str | None = None
    last_name: str | None = None
