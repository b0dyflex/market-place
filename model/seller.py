from uuid import UUID

from pydantic import BaseModel
from product import Product

class Seller(BaseModel):
    name: str
    balance: float
    products: list[Product]
    id: UUID