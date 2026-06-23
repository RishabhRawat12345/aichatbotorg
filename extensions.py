# pyrefly: ignore [missing-import]
from flask_socketio import SocketIO, join_room, emit

# Create a shared SocketIO instance
socketio = SocketIO(cors_allowed_origins="*")

@socketio.on('join')
def on_join(data):
    """
    Client sends: { "name": "Alice" }
    The server puts that client into a room named "Alice".
    From that point on, emitting to room "Alice" will only
    reach that specific socket connection.
    """
    name = data.get("name", "").strip()
    if name:
        join_room(name)
        emit('joined', {"message": f"You have joined room: {name}"})
