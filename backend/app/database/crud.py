"""
The only file that writes actual SQLAlchemy queries. Sits between models.py
(table shape) and complaint_service.py (business logic) — its job is purely
"how do I read/write this table," nothing else.
"""

from sqlalchemy.orm import Session
from app.database.models import Complaint
from app.database.schemas import ComplaintCreate


def create_complaint(db: Session, data: ComplaintCreate) -> Complaint:
    complaint = Complaint(**data.model_dump())
    db.add(complaint)
    db.commit()
    db.refresh(complaint)  # picks up the auto-generated id + created_at
    return complaint


def get_complaint(db: Session, complaint_id: int) -> Complaint | None:
    return db.query(Complaint).filter(Complaint.id == complaint_id).first()


def get_all_complaints(db: Session):
    return db.query(Complaint).order_by(Complaint.created_at.desc()).all()
