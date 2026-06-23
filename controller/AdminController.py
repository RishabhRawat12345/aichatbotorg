# pyrefly: ignore [missing-import]
from flask import request, jsonify
from Schema.AdminValidation import AdminSchema
from Config.db import db, Admin
from controller.NotifyController import send_notifications

def AdminControl():
    try:
        data = request.get_json()
        if not data:
            return jsonify({"message": "Invalid request body"}), 400

        admin_data = AdminSchema(**data)
        new_admin = Admin(
            Name=admin_data.Name,
            Description=admin_data.Description,
            File=admin_data.File,
            Link=admin_data.Link,
            Date_Comp=admin_data.Date_Comp,
            status=admin_data.status,
            peoples=admin_data.peoples,
            group_lead=admin_data.group_lead
        )

        db.session.add(new_admin)
        db.session.commit()
        chat_data=True
        # Automatically store notifications for all recipients
        send_notifications(new_admin)

        return jsonify({
            "message": "admin record created",
            "data": {
                "id": new_admin.id,
                "Name": new_admin.Name,
                "Description": new_admin.Description,
                "File": new_admin.File,
                "Link": new_admin.Link,
                "Date_Comp": new_admin.Date_Comp,
                "status": new_admin.status,
                "peoples": new_admin.peoples,
                "group_lead": new_admin.group_lead,
                "chat_data":chat_data
            }
        }), 201
    except Exception as e:
        return jsonify({"message": f"Error: {str(e)}"}), 400


