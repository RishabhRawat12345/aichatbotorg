# pyrefly: ignore [missing-import]
from controller.AdminController import AdminControl
# pyrefly: ignore [missing-import]
from flask import Blueprint

Admin_bp = Blueprint(
    "Admin_bp",
    __name__
)

@Admin_bp.route("/admin", methods=["POST"])
def create_admin():
    return AdminControl()
