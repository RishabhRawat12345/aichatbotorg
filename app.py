# pyrefly: ignore [missing-import]
from flask import Flask
from Config.db import dbConnect
from router.UserRouter import User_bp

def create_app():
    app=Flask(__name__)

    if dbConnect(app):
        print("database is connected successfully", flush=True)

    @app.route("/")
    def test():
      return "welcome"

    app.register_blueprint(User_bp)
    return app

app = create_app()

if __name__=="__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
