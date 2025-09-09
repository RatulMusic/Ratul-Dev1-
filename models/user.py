# backend/models/user.py
from sqlalchemy import Column, Integer, String, ForeignKey, DateTime, Enum
from sqlalchemy.orm import relationship
from database import Base
from datetime import datetime
import enum
class RoleEnum(str, enum.Enum):
    ADMIN = "admin"
    DONOR = "donor"
    HOSPITAL = "hospital"
# ----------------------
# User Model (for login/auth)
# ----------------------
class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, index=True, nullable=False)
    email = Column(String, unique=True, index=True, nullable=False)
    hashed_password = Column(String, nullable=False)
    role = Column(Enum(RoleEnum), nullable=False)  # <-- EDITED: Added role to User
    # This creates the link to a Donor profile
    donor = relationship("Donor", back_populates="user", uselist=False, cascade="all, delete-orphan") # <-- EDITED: Added relationship
# ----------------------
# Donor Model
# ----------------------
class Donor(Base):
    __tablename__ = "donors"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    # Email is now handled by the User model to avoid duplication
    blood_type = Column(String, nullable=False)
    contact = Column(String, nullable=True)
    
    # --- EDITED: This links the Donor to a specific User ---
    user_id = Column(Integer, ForeignKey("users.id"), unique=True, nullable=False)
    user = relationship("User", back_populates="donor")

    requests = relationship("BloodRequest", back_populates="donor")

# ----------------------
# BloodRequest Model
# ----------------------
class BloodRequest(Base):
    __tablename__ = "blood_requests"

    id = Column(Integer, primary_key=True, index=True)
    donor_id = Column(Integer, ForeignKey("donors.id"))
    requested_blood_type = Column(String, nullable=False)
    hospital_name = Column(String, nullable=False)
    request_date = Column(DateTime, default=datetime.utcnow)

    donor = relationship("Donor", back_populates="requests")

    creator_id = Column(Integer, ForeignKey("users.id"))
    creator = relationship("User") # Links request to the user who created it

    donor = relationship("Donor", back_populates="requests")