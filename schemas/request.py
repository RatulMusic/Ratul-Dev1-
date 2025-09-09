# backend/schemas/request.py
from pydantic import BaseModel
from datetime import datetime
from .auth import UserOut

class RequestBase(BaseModel):
    requested_blood_type: str
    hospital_name: str

class RequestCreate(RequestBase):
    donor_id: int

class RequestUpdate(RequestBase):
    requested_blood_type: str | None = None
    hospital_name: str | None = None

class RequestOut(RequestBase):
    id: int
    donor_id: int
    request_date: datetime
    creator: UserOut # Show who created the request

    class Config:
        from_attributes = True