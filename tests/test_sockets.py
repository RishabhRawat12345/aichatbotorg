import os
os.environ["DATABASE_URL"] = "sqlite:///:memory:"

from app import app
from extensions import socketio
from Config.db import db, Admin

def reset_database():
    with app.app_context():
        db.drop_all()
        db.create_all()

def test_socket_connection_and_notification():
    # Setup database with a sample admin record
    reset_database()
    with app.app_context():
        admin = Admin(
            Name="Socket Test Task",
            peoples="Alice, Bob",
            group_lead="Charlie"
        )
        db.session.add(admin)
        db.session.commit()

    # Create socketio test client
    flask_client = app.test_client()
    socket_client = socketio.test_client(app, flask_test_client=flask_client)

    # Verify connection
    assert socket_client.is_connected()

    # Call the HTTP notification endpoint which triggers the socket emit
    response = flask_client.get("/notify")
    assert response.status_code == 200

    # Get received socket events
    received = socket_client.get_received()
    
    # We should have received a 'notification' event
    notification_events = [event for event in received if event['name'] == 'notification']
    assert len(notification_events) == 1
    
    event_data = notification_events[0]['args'][0]
    assert event_data["name"] == "Socket Test Task"
    assert event_data["peoples"] == "Alice, Bob"
    assert event_data["group_lead"] == "Charlie"
    assert "Peoples are: Alice, Bob | Group Lead: Charlie" in event_data["message"]

    # Disconnect client
    socket_client.disconnect()
