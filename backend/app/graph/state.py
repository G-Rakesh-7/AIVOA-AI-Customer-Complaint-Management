"""
The shared state object every LangGraph node reads from and writes to.
This is the "contract" — when you add a new AI feature, you add a field
here and a new node, not a parallel system.
"""

from typing import TypedDict, Optional


class ComplaintState(TypedDict):
    raw_text: str
    extracted_fields: Optional[dict]
    risk_assessment: Optional[dict]
    summary: Optional[str]
    completeness: Optional[dict]
    capa: Optional[dict]
    final_output: Optional[dict]
