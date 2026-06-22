# pyrefly: ignore [missing-import]
import os

from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    Name = db.Column(db.String(200), nullable=False)
    Email_Address = db.Column(db.String(200), nullable=False, unique=True)
    Phone_No = db.Column(db.Integer, nullable=False)
    role = db.Column(db.String(50), default="employee")
    password = db.Column(db.LargeBinary, nullable=False)

    def __repr__(self):
        return f"<User {self.id}>"

def dbConnect(app):
    app.config["SQLALCHEMY_DATABASE_URI"] = os.getenv(
        "DATABASE_URL",
        "postgresql://myuser:mypassword@127.0.0.1:5432/mydb",
    )
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

    db.init_app(app)

    with app.app_context():
        db.create_all()

    return True
