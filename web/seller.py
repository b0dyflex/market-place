from fastapi import APIRouter
from model.seller import Seller

router = APIRouter(prefix="/seller", tags=["seller"])

@router.get("/", response_model=list[Seller])
def get_all() -> list[Seller]:
    return list[Seller].get_all()

@router.get("/{id}", response_model=Seller)
def get_by_id(id: int) -> Seller:
    return Seller(id)
