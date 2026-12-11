from pydantic import BaseModel, Field

class Product(BaseModel):
    name: str
    price: float = Field(gt=0)
    stock: int = Field(gt=0)

class ProductOut(BaseModel):
    id: int
    name: str
    price:float 
    stock: int
    model_config = {"from_attributes": True}