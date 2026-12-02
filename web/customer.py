from fastapi import APIRouter
from model.customer import Customer

router = APIRouter(prefix="/customer", tags=["customer"])

@router.get("/", response_model=list[Customer])
def get_all() -> list[Customer]:
    return list[Customer].get_all()

@router.get("/{id}", response_model=Customer)
def get_by_id(id: int) -> Customer:
    return Customer(id)
