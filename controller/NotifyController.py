# pyrefly: ignore [missing-import]
from flask import jsonify
from Config.db import db, Admin, Notification
from extensions import socketio


def send_notifications(admin):
    """
    Create Notification DB rows and emit socket events for every
    recipient (member / group_lead) of the given Admin record.
    Called internally after an Admin record is created/updated.
    """
    people_str = admin.peoples   or ""
    lead       = admin.group_lead or ""

    # Build (name, role) list from comma-separated peoples field
    recipients = [
        (name.strip(), "member")
        for name in people_str.split(",")
        if name.strip()
    ]

    # Add / upgrade group lead
    if lead:
        existing_names = [r[0] for r in recipients]
        if lead not in existing_names:
            recipients.append((lead, "group_lead"))
        else:
            recipients = [
                (name, "group_lead" if name == lead else role)
                for name, role in recipients
            ]

    if not recipients:
        return []

    notification_title   = f"New Task: {admin.Name}"
    notification_message = f"You have been assigned a new task: {admin.Name}"

    saved = []
    for person_name, person_role in recipients:
        notif = Notification(
            project_id  = admin.id,
            person_name = person_name,
            person_role = person_role,
            title       = notification_title,
            message     = notification_message,
            is_read     = False
        )
        db.session.add(notif)
        saved.append(notif)

    db.session.commit()

    # Emit socket events after DB commit so IDs are available
    for notif in saved:
        payload = {
            "notification_id": notif.id,
            "project_id"     : notif.project_id,
            "title"          : notif.title,
            "message"        : notif.message,
            "person_role"    : notif.person_role,
            "is_read"        : notif.is_read,
            "created_at"     : notif.created_at.isoformat() if notif.created_at else None,
            "peoples"        : people_str,
            "group_lead"     : lead
        }
        socketio.emit('notification', payload, to=notif.person_name)

    return [name for name, _ in recipients]


def NotifyController():
    """HTTP handler: notify recipients of the latest Admin record."""
    data = Admin.query.order_by(Admin.id.desc()).first()

    if not data:
        return jsonify({"message": "No admin records found"}), 404

    notified = send_notifications(data)

    return jsonify({
        "message" : f"Notification sent and stored for: {', '.join(notified)}",
        "notified": notified
    })

