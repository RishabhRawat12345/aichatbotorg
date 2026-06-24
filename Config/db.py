# pyrefly: ignore [missing-import]
import os

# pyrefly: ignore [missing-import]
from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    Name = db.Column(db.String(200), nullable=False)
    Email_Address = db.Column(db.String(200), nullable=False, unique=True)
    Phone_No = db.Column(db.String(20), nullable=False)
    role = db.Column(db.String(50), default="employee")
    password = db.Column(db.LargeBinary, nullable=False)

    def __repr__(self):
        return f"<User {self.id}>"

class Admin(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    Name = db.Column(db.String(200), nullable=False)
    Description = db.Column(db.Text, nullable=True)
    File = db.Column(db.String(200), nullable=True)
    Link = db.Column(db.String(200), nullable=True)
    Date_Comp = db.Column(db.String(100), nullable=True)
    repo=db.Column(db.String(100),nullable=True)
    status = db.Column(db.String(100), nullable=True)
    peoples = db.Column(db.String(200), nullable=True)
    group_lead = db.Column(db.String(200), nullable=True)

    def __repr__(self):
        return f"<Admin {self.id}>"

class Notification(db.Model):
    id = db.Column(db.Integer, primary_key=True)

    project_id = db.Column(
        db.Integer,
        db.ForeignKey("admin.id"),
        nullable=False
    )

    person_name = db.Column(
        db.String(200),
        nullable=False
    )

    person_role = db.Column(
        db.String(50),
        nullable=False
    )  # member / group_lead

    title = db.Column(
        db.String(200),
        nullable=False
    )

    message = db.Column(
        db.Text,
        nullable=False
    )
    repo=db.Column(db.String(100),nullable=True)

    is_read = db.Column(
        db.Boolean,
        default=False
    )

    created_at = db.Column(
        db.DateTime,
        default=db.func.current_timestamp()
    )

    project = db.relationship(
        "Admin",
        backref="project_notifications"
    )

    def __repr__(self):
        return f"<Notification {self.id}>"

class Chat_Model(db.Model):
    id=db.Column(db.Integer,primary_key=True)
    message=db.Column(db.String(200),nullable=False)
    SenderName=db.Column(db.String(10),nullable=False)
    Date=db.Column(db.String(10),nullable=False)
    
    def __repr__(self):
        return f"<Chat{self.id}>"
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
