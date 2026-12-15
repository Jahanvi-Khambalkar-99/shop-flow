from fastapi import APIRouter, HTTPException, Depends # Dependency injection
from sqlalchemy.orm import Session 
from sqlalchemy import select
from app.schemas import Product, ProductOut
from app.database import get_db
from app.models import ProductDB

router = APIRouter()

products: dict[int, Product] = {}

# GET ENDPOINTS
@router.get("/products", response_model=list[ProductOut])
def share_product_list(max_price: float | None = None, name: str | None = None, skip: int = 0, limit: int = 10, db : Session = Depends(get_db)):
    query = select(ProductDB)
    if max_price is not None: # Concept: Filter
        query = query.where(ProductDB.price <= max_price)
    if name is not None:
        query = query.where(ProductDB.name.ilike(f"%{name}%"))
    query = query.order_by(ProductDB.id).offset(skip).limit(limit)
    rows = db.scalars(query).all()
    return rows
    # return [{"id": p.id, "name": p.name, "price": p.price, "stock": p.stock} for p in rows]

@router.get("/products/{product_id}", response_model=ProductOut)
def get_product(product_id : int, db: Session = Depends(get_db)):
    product = db.get(ProductDB, product_id)
    if product is None:
        raise HTTPException(status_code=404, detail="Product ID not found")
    return product
    # return products[product_id]
    

# POST ENDPOINTS
@router.post("/products", status_code=201, response_model=ProductOut)
def create_product(product: Product, db: Session = Depends(get_db)):
    db_product = ProductDB(name = product.name, price = product.price, stock= product.stock)
    db.add(db_product)
    db.commit()
    db.refresh(db_product)
    return db_product
    # return {"id" : db_product.id, "name": db_product.name, "price": db_product.price, "stock": db_product.stock}
    # new_id = len(products) + 1
    # products[new_id] = product
    # return {"id" : new_id, "product" : product}


# PUT ENDPOINTS
@router.put("/products/{product_id}", response_model=ProductOut)
def update_details(product_id: int, product: Product, db: Session = Depends(get_db)):
    db_product = db.get(ProductDB, product_id)
    if db_product is None:
        raise HTTPException(status_code=404, detail="No Product with this product id")
    db_product.name = product.name
    db_product.price = product.price
    db_product.stock = product.stock
    db.commit()
    db.refresh(db_product)
    return db_product


# DELETE ENDPOINTS
@router.delete("/products/{product_id}")
def delete_product(product_id: int, db: Session = Depends(get_db)):
    product_to_delete = db.get(ProductDB, product_id)
    if product_to_delete is None:
        raise HTTPException(status_code=404, detail="No Product with that id to delete")
    db.delete(product_to_delete)
    db.commit()
    return {"message": f"Product with id - {product_id} is deleted"}
        