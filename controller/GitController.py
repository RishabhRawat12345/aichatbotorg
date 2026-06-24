# pyrefly: ignore [missing-import]
from flask import request, jsonify
from Config.db import db, Notification


def GitUpdateController():
    """
    Receives a GitHub push event payload forwarded by n8n and stores
    it as a Notification record for dashboard display.

    Expected JSON body:
    {
        "github_user":    "octocat",
        "pusher_name":    "Octocat",
        "repo":           "my-repo",
        "repo_url":       "https://github.com/octocat/my-repo",
        "branch":         "main",
        "commit_message": "Fix login bug",
        "commit_sha":     "abc123...",
        "pushed_at":      "2026-06-24T06:00:00Z"
    }
    """
    data = request.get_json(silent=True)

    if not data:
        return jsonify({"error": "Invalid or missing JSON body"}), 400

    github_user    = data.get("github_user", "")
    pusher_name    = data.get("pusher_name", "")
    repo           = data.get("repo", "")
    repo_url       = data.get("repo_url", "")
    branch         = data.get("branch", "")
    commit_message = data.get("commit_message", "")
    commit_sha     = data.get("commit_sha", "")
    pushed_at      = data.get("pushed_at", "")

    # Build a human-readable title and message for the notification
    title   = f"[{repo}] Push by {github_user} → {branch}"
    message = (
        f"Commit: {commit_message}\n"
        f"SHA: {commit_sha}\n"
        f"Pushed at: {pushed_at}\n"
        f"Repo URL: {repo_url}"
    )

    notif = Notification(
        # No linked Admin project for git-push events → use None (FK is nullable)
        project_id  = None,
        person_name = github_user or pusher_name,
        person_role = "developer",
        title       = title,
        message     = message,
        repo        = repo,
        is_read     = False,
    )

    db.session.add(notif)
    db.session.commit()

    return jsonify({
        "success": True,
        "message": "Git activity recorded",
        "notification_id": notif.id,
        "github_user": github_user,
        "repo": repo,
        "branch": branch,
    }), 201
