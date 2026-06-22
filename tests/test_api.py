import os

os.environ["DATABASE_URL"] = "sqlite:///:memory:"

from app import app
from Config.db import db


def sample_user():
    return {
        "Name": "Rishabh",
        "Email_Address": "rishabh@example.com",
        "Phone_No": 1234567890,
        "role": "employee",
        "password": "secret123",
    }


def reset_database():
    with app.app_context():
        db.drop_all()
        db.create_all()


def test_home_route_returns_welcome(capsys):
    reset_database()
    client = app.test_client()

    response = client.get("/")

    assert response.status_code == 200
    assert response.get_data(as_text=True) == "welcome"

    with capsys.disabled():
        print("GET / passed:", response.get_data(as_text=True))


def test_signup_controller_creates_user(capsys):
    reset_database()
    client = app.test_client()
    payload = sample_user()

    response = client.post("/create", json=payload)

    assert response.status_code == 201
    assert response.get_json() == {
        "message": "user created",
        "data": payload,
    }

    with capsys.disabled():
        print("POST /create passed:", response.get_json())


def test_signup_controller_rejects_duplicate_user(capsys):
    reset_database()
    client = app.test_client()
    payload = sample_user()

    first_response = client.post("/create", json=payload)
    second_response = client.post("/create", json=payload)

    assert first_response.status_code == 201
    assert second_response.status_code == 400
    assert second_response.get_json() == {"message": "user already exist"}

    with capsys.disabled():
        print("POST /create duplicate test passed:", second_response.get_json())


def test_signin_controller_logs_in_user(capsys):
    reset_database()
    client = app.test_client()
    payload = sample_user()

    client.post("/create", json=payload)
    response = client.post("/signin", json={
        "Email_Address": payload["Email_Address"],
        "password": payload["password"],
    })
    response_data = response.get_json()

    assert response.status_code == 200
    assert response_data["message"] == "login successful"
    assert response_data["data"]["Email_Address"] == payload["Email_Address"]
    assert response_data["data"]["Name"] == payload["Name"]

    with capsys.disabled():
        print("POST /signin passed:", response_data)


def test_signin_controller_rejects_wrong_password(capsys):
    reset_database()
    client = app.test_client()
    payload = sample_user()

    client.post("/create", json=payload)
    response = client.post("/signin", json={
        "Email_Address": payload["Email_Address"],
        "password": "wrong-password",
    })

    assert response.status_code == 401
    assert response.get_json() == {"message": "invalid email or password"}

    with capsys.disabled():
        print("POST /signin wrong password test passed:", response.get_json())
