# backend/routers/requests.py
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from deps import get_db
from utils.security import require_role, get_current_user
from models.user import User, BloodRequest, RoleEnum
from schemas.request import RequestOut, RequestCreate, RequestUpdate

router = APIRouter(prefix="/requests", tags=["Requests"])

# GOAL: Create a blood request
# ROLES: Hospital, Admin
@router.post("/", response_model=RequestOut)
def create_request(
    request_data: RequestCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role([RoleEnum.HOSPITAL, RoleEnum.ADMIN]))
):
    new_request = BloodRequest(
        **request_data.model_dump(),
        creator_id=current_user.id # Automatically assign the creator
    )
    db.add(new_request)
    db.commit()
    db.refresh(new_request)
    return new_request

# GOAL: List all blood requests
# ROLES: Any logged-in user
@router.get("/", response_model=List[RequestOut])
def list_requests(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    requests = db.query(BloodRequest).all()
    return requests

# GOAL: Update a blood request
# ROLES: Admin or the Hospital that created it
@router.put("/{request_id}", response_model=RequestOut)
def update_request(
    request_id: int,
    request_update: RequestUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    db_request = db.query(BloodRequest).filter(BloodRequest.id == request_id).first()
    if not db_request:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Request not found")

    # Authorization check
    is_admin = current_user.role == RoleEnum.ADMIN
    is_creator = db_request.creator_id == current_user.id

    if not (is_admin or is_creator):
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Not authorized to update this request")

    update_data = request_update.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(db_request, key, value)
    
    db.add(db_request)
    db.commit()
    db.refresh(db_request)
    return db_request

# GOAL: Delete a blood request
# ROLES: Admin or the Hospital that created it
@router.delete("/{request_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_request(
    request_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    db_request = db.query(BloodRequest).filter(BloodRequest.id == request_id).first()
    if not db_request:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Request not found")

    # Authorization check
    is_admin = current_user.role == RoleEnum.ADMIN
    is_creator = db_request.creator_id == current_user.id
    
    if not (is_admin or is_creator):
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Not authorized to delete this request")
        
    db.delete(db_request)
    db.commit()
    return None