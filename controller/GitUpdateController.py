# pyrefly: ignore [missing-import]
from flask import jsonify
# pyrefly: ignore [missing-import]
from flask import request
from datetime import datetime



def git_update():
    try:
        # Handle both raw JSON and stringified JSON
        data = request.get_json(force=True, silent=True)
        print("N8n data is",data)
        if not data:
            raw = request.data.decode('utf-8')
            data = jsonify.loads(raw) if raw else None

        if not data:
            return jsonify({"success": False, "message": "No JSON body received"}), 400

        # If n8n wraps in array, take first item
        if isinstance(data, list):
            data = data[0]

        # ── Extract all fields ──
        github_user    = data.get('github_user', '')
        pusher_name    = data.get('pusher_name', '')
        repo           = data.get('repository_name', '')
        repo_url       = data.get('repository_url', '')
        branch         = data.get('branch', '')
        commit_message = data.get('commit_message', '')
        commit_sha     = data.get('commit_sha', '')
        pushed_at      = data.get('commit_timestamp', '')
        files_added    = data.get('files_added', [])
        files_modified = data.get('files_modified', [])
        files_removed  = data.get('files_removed', [])
        files_changed  = data.get('files_changed', [])

        # ── Log to console ──
        print(f"[GIT PUSH] {pusher_name} pushed to {repo}/{branch}")
        print(f"  Commit   : {commit_sha[:7]} — {commit_message}")
        print(f"  At       : {pushed_at}")
        print(f"  Added    : {files_added}")
        print(f"  Modified : {files_modified}")
        print(f"  Removed  : {files_removed}")

        return jsonify({
            "success": True,
            "message": "Git update processed",
            "data": {
                "github_user":    github_user,
                "pusher_name":    pusher_name,
                "repo":           repo,
                "repo_url":       repo_url,
                "branch":         branch,
                "commit_message": commit_message,
                "commit_sha":     commit_sha,
                "pushed_at":      pushed_at,
                "files_added":    files_added,
                "files_modified": files_modified,
                "files_removed":  files_removed,
                "files_changed":  files_changed,
                "received_at":    datetime.utcnow().isoformat() + "Z"
            }
        }), 200

    except Exception as e:
        print(f"[ERROR] {str(e)}")
        return jsonify({"success": False, "message": str(e)}), 500