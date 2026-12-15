from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health_status():
    response = client.get("/health")
    assert response.status_code == 200


def test_health_body():
    response = client.get("/health")
    data = response.json()
    assert data["status"] == "ok"


def test_unknown_route():
    response = client.get("/definitely-not-existing")
    assert response.status_code == 404


def test_info_reads_environment(monkeypatch):
    monkeypatch.setenv("APP_ENV", "ci")
    monkeypatch.setenv("STUDENT_GROUP", "PI-232")
    response = client.get("/info")
    assert response.status_code == 200
    assert response.json() == {"environment": "ci", "student_group": "PI-232"}
