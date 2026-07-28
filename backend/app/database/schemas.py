"""
Pydantic schemas — the API's request/response contract, kept separate from
the SQLAlchemy models (models.py is about storage; this is about what shape
of JSON goes over HTTP).
"""

from pydantic import BaseModel
from typing import Optional
from datetime import datetime


class ComplaintAnalyzeRequest(BaseModel):
    raw_text: str


class ComplaintCreate(BaseModel):
    complaint_source: Optional[str] = None
    customer_name: Optional[str] = None
    product_name: Optional[str] = None
    product_strength: Optional[str] = None
    batch_number: Optional[str] = None
    affected_quantity: Optional[str] = None
    manufacturing_date: Optional[str] = None
    expiry_date: Optional[str] = None
    originating_site_block: Optional[str] = None
    impacted_npm: Optional[str] = None
    complaint_category: Optional[str] = None
    structured_defect_summary: Optional[str] = None
    severity: Optional[str] = None
    suggested_next_action: Optional[str] = None
    initial_risk_assessment: Optional[str] = None
    completeness_check: Optional[str] = None
    capa_recommendation: Optional[str] = None
    status: Optional[str] = "Pending Triage"


class ComplaintOut(ComplaintCreate):
    id: int
    created_at: datetime

    class Config:
        from_attributes = True  # lets this read straight from a SQLAlchemy row
