# backend/schemas/donor.py
from pydantic import BaseModel
from .auth import UserOut # We'll nest this for detailed responses

# Schema for updating a donor's info. All fields are optional.
class DonorUpdate(BaseModel):
    name: str | None = None
    blood_type: str | None = None
    contact: str | None = None

# Schema for the API response when fetching a donor
class DonorOut(BaseModel):
    id: int
    name: str
    blood_type: str
    contact: str | None
    user: UserOut # Include the related user's public info

    class Config:
        from_attributes = True