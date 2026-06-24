# pyrefly: ignore [missing-import]
from flask import Flask
from Config.db import dbConnect
from router.UserRouter import User_bp
from router.AdminRouter import Admin_bp
from router.GitRouter import Git_bp
from extensions import socketio

def create_app():
    app=Flask(__name__)

    if dbConnect(app):
        print("database is connected successfully", flush=True)

    @app.route("/")
    def test():
      return "welcome"

    app.register_blueprint(User_bp)
    app.register_blueprint(Admin_bp)
    app.register_blueprint(Git_bp)
    socketio.init_app(app)
    return app

app = create_app()

if __name__=="__main__":
    socketio.run(app, host="0.0.0.0", port=5000, debug=True, allow_unsafe_werkzeug=True)


# test the n8n data