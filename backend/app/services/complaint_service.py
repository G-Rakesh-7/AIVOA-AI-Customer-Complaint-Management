"""
Business logic for complaints — sits between the API layer (complaint.py)
and the raw DB queries (crud.py). This is where you'd add rules like
"don't allow saving a complaint with no product name" later, without
touching either the API route or the SQL query.
"""

from sqlalchemy.orm import Session
from app.database import crud
from app.database.schemas import ComplaintCreate


def save_complaint(db: Session, data: ComplaintCreate):
    return crud.create_complaint(db, data)


def list_complaints(db: Session):
    return crud.get_all_complaints(db)


def get_complaint_by_id(db: Session, complaint_id: int):
    return crud.get_complaint(db, complaint_id)
