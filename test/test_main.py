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