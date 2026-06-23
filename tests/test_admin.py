import os

os.environ["DATABASE_URL"] = "sqlite:///:memory:"

from app import app
from Config.db import db

def sample_admin():
    return {
        "Name": "Project Phoenix",
        "Description": "A secret project to build awesome features.",
        "File": "phoenix.pdf",
        "Link": "https://example.com/phoenix",
        "Date_Comp": "2026-12-31",
        "status": "in-progress",
        "peoples": "John, Doe, Smith",
        "group_lead": "Alice"
    }

def reset_database():
    with app.app_context():
        db.drop_all()
        db.create_all()

def test_admin_creation_success(capsys):
    reset_database()
    client = app.test_client()
    payload = sample_admin()

    response = client.post("/admin", json=payload)
    response_data = response.get_json()

    assert response.status_code == 201
    assert response_data["message"] == "admin record created"
    assert response_data["data"]["Name"] == payload["Name"]
    assert response_data["data"]["Description"] == payload["Description"]
    assert response_data["data"]["File"] == payload["File"]
    assert response_data["data"]["Link"] == payload["Link"]
    assert response_data["data"]["Date_Comp"] == payload["Date_Comp"]
    assert response_data["data"]["status"] == payload["status"]
    assert response_data["data"]["peoples"] == payload["peoples"]
    assert response_data["data"]["group_lead"] == payload["group_lead"]
    assert "id" in response_data["data"]

    with capsys.disabled():
        print("POST /admin success test passed:", response_data)

def test_admin_creation_missing_required_field(capsys):
    reset_database()
    client = app.test_client()
    # Missing 'Name' which is required
    payload = {
        "Description": "Missing name",
        "status": "pending"
    }

    response = client.post("/admin", json=payload)
    response_data = response.get_json()

    assert response.status_code == 400
    assert "Error" in response_data["message"]

    with capsys.disabled():
        print("POST /admin missing name test passed:", response_data)
