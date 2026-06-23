from pydantic import BaseModel
from typing import Optional

class AdminSchema(BaseModel):
    Name: str
    Description: Optional[str] = None
    File: Optional[str] = None
    Link: Optional[str] = None
    Date_Comp: Optional[str] = None
    status: str = "pending"
    peoples: Optional[str] = None
    group_lead: Optional[str] = None