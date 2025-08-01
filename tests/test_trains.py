from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_create_train():
    response = client.post("/trains/", json={
        "name": "Express",
        "destination": "Paris",
        "departure_time": "10:00"
    })
    assert response.status_code == 201
    assert response.json()["name"] == "Express"

def test_get_all_trains():
    response = client.get("/trains/")
    assert response.status_code == 200
    assert isinstance(response.json(), list)

def test_get_train_by_id():
    create_response = client.post("/trains/", json={
        "name": "Local",
        "destination": "Berlin",
        "departure_time": "12:00"
    })
    train_id = create_response.json()["id"]
    response = client.get(f"/trains/{train_id}")
    assert response.status_code == 200
    assert response.json()["destination"] == "Berlin"

def test_update_train():
    create_response = client.post("/trains/", json={
        "name": "Fast",
        "destination": "Madrid",
        "departure_time": "14:00"
    })
    train_id = create_response.json()["id"]
    response = client.put(f"/trains/{train_id}", json={
        "name": "Ultra Fast",
        "destination": "Madrid",
        "departure_time": "15:00"
    })
    assert response.status_code == 200
    assert response.json()["name"] == "Ultra Fast"

def test_delete_train():
    create_response = client.post("/trains/", json={
        "name": "Slow",
        "destination": "Rome",
        "departure_time": "16:00"
    })
    train_id = create_response.json()["id"]
    response = client.delete(f"/trains/{train_id}")
    assert response.status_code == 204

def test_filter_by_destination():
    client.post("/trains/", json={
        "name": "Regional",
        "destination": "Vienna",
        "departure_time": "18:00"
    })
    response = client.get("/trains/?destination=Vienna")
    assert response.status_code == 200
    assert all(train["destination"] == "Vienna" for train in response.json())

def test_train_not_found():
    response = client.get("/trains/999")
    assert response.status_code == 404
    assert response.json()["detail"] == "Train not found"
