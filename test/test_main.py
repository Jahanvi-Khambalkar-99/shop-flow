from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_create_product_invalid_price():
    response = client.post("/products", json={"name": "Pen", "price": "cvg", "stock": "20"})
    assert response.status_code == 422

def test_create_product():
    response = client.post("/products", json={"name": "test_pen", "price": "123", "stock": "23"})
    assert response.status_code == 201
    data = response.json()
    assert data["name"] == "test_pen"
    assert "id" in data
    # client.delete(f"/products/{data["id"]}")
    print(response.status_code)

def test_get_product():
    created = client.post("/products", json={"name":"test pen", "price":2.5, "stock":10}).json()
    response = client.get(f"/products/{created['id']}")
    print(created)
    assert response.status_code == 200
    assert response.json()["name"] == "test pen"
    # client.delete(f"/products/{created['id']}")
    print(response.status_code)

def test_get_missing_product():
    response = client.get("/products/999999999")
    assert response.status_code == 404
    print(response.status_code)

def test_update_product():
    created = client.post("/products", json={"name":"test pen", "price": 12, "stock":20}).json()
    response = client.put(f"/products/{created['id']}", json={"name": "new test pen", "price": 21, "stock":20})
    assert response.status_code == 200
    assert response.json()["name"] == "new test pen"
    assert response.json()["stock"] == 20
    # client.delete(f"/products/{created['id']}")
    print(response.status_code)

def test_delete_product():
    created = client.post("/products", json={"name":"test pen", "price": 12, "stock":20}).json()
    response = client.delete(f"/products/{created["id"]}")
    assert response.status_code == 200
    print(response.status_code)
    # assert client.get(f"/products/{created["id"]}").status_code == 404
    # print(response.status_code)
    
def test_update_missing_product():
    response = client.put(f"products/999999", json={"name": "x", "price": 1.0, "stock": 1})
    assert response.status_code == 404
    print(response.status_code)
    
def test_delete_missing_product():
    response = client.delete("/products/999999")
    assert response.status_code == 404
    print(response.status_code)

def test_create_product_empty_name():
    response = client.post("/products", json={"name": "", "price":2.5, "stock":23})
    assert response.status_code == 422
    print(response.status_code)

def test_search_products_by_name():
    client.post("/products", json={"name": "Blue Pen", "price": 2.5, "stock": 10})
    client.post("/products", json={"name": "Notebook", "price": 5.0, "stock": 5})
    response = client.get("/products?name=pen")
    assert response.status_code == 200
    results = response.json()
    assert len(results) == 1
    assert results[0]["name"] == "Blue Pen"
    print(response.status_code)






