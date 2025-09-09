# backend/routers/donors.py
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from deps import get_db
from utils.security import require_role, get_current_user
from models.user import User, Donor, RoleEnum
from schemas.donor import DonorOut, DonorUpdate

router = APIRouter(prefix="/donors", tags=["Donors"])

# GOAL: List all donors
# ROLES: Admin, Hospital
@router.get("/", response_model=List[DonorOut])
def list_donors(
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role([RoleEnum.ADMIN, RoleEnum.HOSPITAL]))
):
    donors = db.query(Donor).all()
    return donors

# GOAL: Get a specific donor's details
# ROLES: Admin, Hospital, or the Donor themselves
@router.get("/{donor_id}", response_model=DonorOut)
def get_donor(
    donor_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    donor = db.query(Donor).filter(Donor.id == donor_id).first()
    if not donor:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Donor not found")

    # Authorization check
    is_admin_or_hospital = current_user.role in [RoleEnum.ADMIN, RoleEnum.HOSPITAL]
    is_the_actual_donor = current_user.donor and current_user.donor.id == donor_id

    if not (is_admin_or_hospital or is_the_actual_donor):
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Not authorized to view this donor")
        
    return donor

# GOAL: Update a donor's info
# ROLES: Admin or the Donor themselves
@router.put("/{donor_id}", response_model=DonorOut)
def update_donor(
    donor_id: int,
    donor_update: DonorUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    donor = db.query(Donor).filter(Donor.id == donor_id).first()
    if not donor:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Donor not found")

    # Authorization check
    is_admin = current_user.role == RoleEnum.ADMIN
    is_the_actual_donor = current_user.donor and current_user.donor.id == donor_id

    if not (is_admin or is_the_actual_donor):
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Not authorized to update this donor")

    # Update the data
    update_data = donor_update.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(donor, key, value)
    
    db.add(donor)
    db.commit()
    db.refresh(donor)
    return donor

# GOAL: Delete a donor
# ROLES: Admin only
@router.delete("/{donor_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_donor(
    donor_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role([RoleEnum.ADMIN]))
):
    donor = db.query(Donor).filter(Donor.id == donor_id).first()
    if not donor:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Donor not found")
    
    # The user associated with this donor will also be deleted
    # because of the `cascade` option we set on the relationship.
    user_to_delete = db.query(User).filter(User.id == donor.user_id).first()
    
    db.delete(user_to_delete)
    db.commit()
    return None