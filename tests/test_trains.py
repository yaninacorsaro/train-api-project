import logging
from fastapi.testclient import TestClient
from app.main import app

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

client = TestClient(app)

def test_create_train():
    logger.info("Starting test_create_train")
    response = client.post("/trains/", json={
        "name": "Roca",
        "destination": "La Plata",
        "departure_time": "2025-08-01T10:00:00"
    })
    assert response.status_code == 201
    data = response.json()
    logger.info(f"Train created: {data}")
    assert data["name"] == "Roca"

def test_get_trains():
    logger.info("Starting test_get_trains")
    response = client.get("/trains/")
    assert response.status_code == 200
    data = response.json()
    logger.info(f"All trains: {data}")
    assert isinstance(data, list)

def test_filter_trains_by_destination():
    logger.info("Starting test_filter_trains_by_destination")
    response = client.get("/trains/?destination=La Plata")
    assert response.status_code == 200
    data = response.json()
    logger.info(f"Filtered by destination: {data}")
    for train in data:
        assert train["destination"] == "La Plata"

def test_update_train():
    logger.info("Starting test_update_train")
    update_data = {
        "name": "Sarmiento",
        "destination": "Once",
        "departure_time": "2025-08-01T11:00:00"
    }
    response = client.put("/trains/1", json=update_data)
    assert response.status_code == 200
    data = response.json()
    logger.info(f"Updated train: {data}")
    assert data["name"] == "Sarmiento"

def test_delete_train():
    logger.info("Starting test_delete_train")
    response = client.delete("/trains/1")
    assert response.status_code == 204

def test_train_not_found():
    logger.info("Starting test_train_not_found")
    response = client.get("/trains/999")
    assert response.status_code == 404
    logger.info("Correctly received 404 for non-existent train")
