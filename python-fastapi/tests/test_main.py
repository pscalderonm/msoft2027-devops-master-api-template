from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_health_check():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok", "version": "1.0.0"}


def test_sumar_positivos():
    response = client.get("/sumar/3/5")
    assert response.status_code == 200
    assert response.json() == {"a": 3, "b": 5, "resultado": 8}
