from pydantic import BaseModel
from uuid import UUID as uuid


class Product(BaseModel):
    id: uuid
    name: str
    description: str
    price: float
    quantity: int
    
class getProduct(BaseModel):
    id: uuid
    name: str
    description: str
    price: float
    quantity: int