from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI()

class Product(BaseModel):
    name: str
    price: float = Field(gt=0)
    stock: int = Field(gt=0)

products: dict[int, Product] = {}

# GET ENDPOINTS
@app.get("/products")
def share_product_list():
    return products

@app.get("/products/{product_id}")
def get_product(product_id : int):
    if product_id not in products:
        raise HTTPException(status_code=404, detail="Product ID not found")
    return products[product_id]
    

# POST ENDPOINTS
@app.post("/products", status_code=201)
def create_product(product: Product): 
    new_id = len(products) + 1
    products[new_id] = product
    return {"id" : new_id, "product" : product}


# PUT ENDPOINTS
@app.put("/products/{product_id}")
def update_details(product_id: int, product: Product):
    if product_id in products:
        products[product_id] = product
    else:
        raise HTTPException(status_code=404, detail="No Product with this product id")
    
# DELETE ENDPOINTS
@app.delete("/products/{product_id}")
def delete_product(product_id: int):
    if product_id in products:
        deleted_product = products.pop(product_id)
        return {"message" : f"{product_id} : {deleted_product.name} is deleted"}
    else:
        raise HTTPException(status_code=404, detail="No Product with that id to delete")