# pyrefly: ignore [missing-import]
from controller.UserController import UserSignin, UserSignup
# pyrefly: ignore [missing-import]
from flask import Blueprint

User_bp=Blueprint(
    "User_bp",
    __name__
)

@User_bp.route("/create",methods=["POST"])
def create_user():
    return UserSignup()

@User_bp.route("/signin",methods=["POST"])
def signin_user():
    return UserSignin()
