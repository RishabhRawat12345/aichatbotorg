# pyrefly: ignore [missing-import]
from bcrypt import gensalt
import bcrypt
# pyrefly: ignore [missing-import]
from flask import jsonify, request
from Schema.userValidate import UserSchema
from Config.db import User,db
import bcrypt
def UserSignup():
    data=request.get_json()
    userdata=UserSchema(**data)
    name=userdata.Name
    email_Adress=userdata.Email_Address
    phone_No=userdata.Phone_No
    role=userdata.role
    password=userdata.password
     

    password_byte=password.encode("utf-8")

    new_pass=bcrypt.hashpw(password_byte,bcrypt.gensalt())
    # check userexist

    exisiting_user=User.query.filter_by(
        Email_Address=userdata.Email_Address
    ).first()

    if exisiting_user:
        return jsonify({"message": "user already exist"}), 400

    new_user=User(
        Name=name,
        Email_Address=email_Adress,
        Phone_No=phone_No,
        role=role,
        password=new_pass
    )

    db.session.add(new_user)
    db.session.commit()
    return jsonify({"message": "user created", "data": data}), 201

def UserSignin():
    data=request.get_json()
    new_data=UserSchema(**data)

    existing_user=User.query.filter_by(
        Email_Address=new_data.Email_Address
    ).first()
    if(existing_user.role=="group_lead"):
        data=True
    if not existing_user:
        return jsonify({"message": "invalid email or password"}), 401

    password_matches = bcrypt.checkpw(
        new_data.password.encode("utf-8"),
        existing_user.password,
    )

    if not password_matches:
        return jsonify({"message": "invalid email or password"}), 401

    return jsonify({
        "message": "login successful",
        "data": {
            "id": existing_user.id,
            "Name": existing_user.Name,
            "Email_Address": existing_user.Email_Address,
            "Phone_No": existing_user.Phone_No,
            "role": existing_user.role,
            "data":data,
        },
    }), 200
