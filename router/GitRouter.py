# pyrefly: ignore [missing-import]
from flask import Blueprint
# pyrefly: ignore [missing-import]
from controller.GitController import GitUpdateController

Git_bp = Blueprint("Git_bp", __name__)

@Git_bp.route("/api/git-update", methods=["POST"])
def git_update():
    return GitUpdateController()
