"""
The Complaint table. Field names mirror the JSON keys the LangGraph pipeline
produces, so saving a complaint is a near-direct mapping from AI output to row.
"""

from sqlalchemy import Column, Integer, String, Text, DateTime
from sqlalchemy.sql import func
from app.database.database import Base


class Complaint(Base):
    __tablename__ = "complaints"

    id = Column(Integer, primary_key=True, index=True)

    # Section 1: Origin & Customer Details
    complaint_source = Column(String(255), nullable=True)
    customer_name = Column(String(255), nullable=True)

    # Section 2: Product & Batch Identification
    product_name = Column(String(255), nullable=True)
    product_strength = Column(String(100), nullable=True)
    batch_number = Column(String(100), nullable=True)
    affected_quantity = Column(String(100), nullable=True)
    manufacturing_date = Column(String(100), nullable=True)
    expiry_date = Column(String(100), nullable=True)

    # Section 3: Facility & Material Impact
    originating_site_block = Column(String(255), nullable=True)
    impacted_npm = Column(String(255), nullable=True)

    # Section 4: Defect Analysis
    complaint_category = Column(String(255), nullable=True)
    structured_defect_summary = Column(Text, nullable=True)

    # AI Copilot Risk Assessment
    severity = Column(String(50), nullable=True)
    suggested_next_action = Column(String(255), nullable=True)
    initial_risk_assessment = Column(Text, nullable=True)

    # Bonus AI features
    completeness_check = Column(Text, nullable=True)       # missing fields, as text
    capa_recommendation = Column(Text, nullable=True)

    # Workflow status shown in the UI badge
    status = Column(String(50), default="Pending Triage")

    created_at = Column(DateTime(timezone=True), server_default=func.now())
