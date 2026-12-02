from fastapi import APIRouter
from model.product import Product

router = APIRouter(prefix="/product", tags=["product"])

@router.get("/", response_model=list[Product])
def get_all() -> list[Product]:
    return list[Product].get_all()

@router.get("/{id}", response_model=Product)
def get_by_id(id: int) -> Product:
    return Product(id)

@router.post("/", response_model=Product)
def create_product(product: Product) -> Product:
    return Product(**product.dict())