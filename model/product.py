from uuid import UUID

from pydantic import BaseModel

class Product(BaseModel):
    name: str
    price: float
    description: str
    score: float
    id: UUID
