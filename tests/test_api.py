from fastapi.testclient import TestClient
from src.api.main import app

client = TestClient(app)

def test_health():
    r = client.get("/")
    assert r.status_code == 200

def test_predict():
    r = client.post("/predict", json={
        "file_id":              "test_001",
        "size_mb":              200,
        "last_access_days_ago": 2,
        "access_count_7d":      15,
        "access_count_30d":     40
    })
    assert r.status_code == 200
    assert r.json()["tier"] in ("HOT", "COLD")