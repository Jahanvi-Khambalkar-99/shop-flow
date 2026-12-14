from pydantic import BaseModel, Field

class Product(BaseModel):
    name: str = Field(min_length=1)
    price: float = Field(gt=0)
    stock: int = Field(gt=0)
    model_config = {"str_strip_whitespace": True}

class ProductOut(BaseModel):
    id: int
    name: str
    price:float 
    stock: int
    model_config = {"from_attributes": True}