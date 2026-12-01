from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI()

class Product(BaseModel):
    name: str
    price: float = Field(gt=0)
    stock: int = Field(gt=0)

products: dict[int, Product] = {}

@app.post("/products", status_code=201)
def create_product(product: Product): 
    new_id = len(products) + 1
    products[new_id] = product
    return {"id" : new_id, "product" : product}
    


@app.get("/products")
def share_product_list():
    return products
