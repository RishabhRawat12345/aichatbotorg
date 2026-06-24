# pyrefly: ignore [missing-import]
from flask import Blueprint
# pyrefly: ignore [missing-import]
from controller.GitUpdateController import git_update

Git_bp = Blueprint("Git_bp", __name__)

@Git_bp.route("/git-update", methods=["POST"])
def git_updater():
    return git_update()
