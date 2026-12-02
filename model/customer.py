from uuid import UUID

from pydantic import BaseModel

class Customer(BaseModel):
    name: str
    balance: float
    orders: list
    id: UUID