from pydantic import BaseModel, EmailStr
from typing import Optional

class UserSchema(BaseModel):
    Email_Address: EmailStr
    password: str
    Name: Optional[str] = None
    Phone_No: Optional[int] = None
    role: Optional[str] = "employee"