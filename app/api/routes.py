from fastapi import APIRouter
from app.models.product import Product

router = APIRouter()

@router.get("/products", response_model=list[Product])
async def get_products():
    return [
        {"id": 1, "name": "Laptop", "price": 1500.0},
        {"id": 2, "name": "Phone", "price": 800.0}
    ]
