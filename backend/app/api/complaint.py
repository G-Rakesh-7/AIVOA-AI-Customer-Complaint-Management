"""
CRUD endpoints for saved complaints — save, list, fetch one. All actual
query logic lives in database/crud.py via services/complaint_service.py;
this file is purely HTTP routing + validation.
"""

import logging
from typing import List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database.database import get_db
from app.database.schemas import ComplaintCreate, ComplaintOut
from app.services import complaint_service

logger = logging.getLogger(__name__)
router = APIRouter()


@router.post("/complaints", response_model=ComplaintOut)
def create_complaint(payload: ComplaintCreate, db: Session = Depends(get_db)):
    return complaint_service.save_complaint(db, payload)


@router.get("/complaints", response_model=List[ComplaintOut])
def read_complaints(db: Session = Depends(get_db)):
    return complaint_service.list_complaints(db)


@router.get("/complaints/{complaint_id}", response_model=ComplaintOut)
def read_complaint(complaint_id: int, db: Session = Depends(get_db)):
    complaint = complaint_service.get_complaint_by_id(db, complaint_id)
    if not complaint:
        raise HTTPException(status_code=404, detail="Complaint not found")
    return complaint
