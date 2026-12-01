from pydantic import BaseModel
from uuid import UUID as uuid

class Customer(BaseModel):
    id: uuid
    name: str
    email: str
    
class getCustomer(BaseModel):
    id: uuid
    name: str
    email: str