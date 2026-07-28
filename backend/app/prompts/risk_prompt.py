"""Prompt for Node 2: risk classification + the two bonus AI features."""

RISK_SYSTEM_PROMPT = (
    "You are a pharma QA risk assessor. Respond with ONLY valid JSON, no commentary."
)


def build_risk_prompt(raw_text: str, extracted_fields: dict) -> str:
    return f"""
Based on this complaint, return JSON with keys:
severity ("Critical"/"Major"/"Minor"), suggested_next_action (short string),
initial_risk_assessment (1-2 sentence explanation).

Complaint text:
{raw_text}

Extracted fields:
{extracted_fields}
"""


COMPLETENESS_SYSTEM_PROMPT = (
    "You check pharma complaint records for missing required information. "
    "Respond with ONLY valid JSON, no commentary."
)


def build_completeness_prompt(extracted_fields: dict) -> str:
    return f"""
Given these extracted complaint fields, return JSON with keys:
missing_fields (array of field names that are null or missing),
is_complete (boolean).

Extracted fields:
{extracted_fields}
"""


CAPA_SYSTEM_PROMPT = (
    "You are a pharma QA specialist recommending Corrective and Preventive "
    "Actions (CAPA). Respond with ONLY valid JSON, no commentary."
)


def build_capa_prompt(raw_text: str, risk_assessment: dict) -> str:
    return f"""
Based on this complaint and its risk assessment, return JSON with keys:
recommended_capa (2-3 sentence corrective/preventive action recommendation),
capa_priority ("Immediate"/"Scheduled"/"Routine").

Complaint text:
{raw_text}

Risk assessment:
{risk_assessment}
"""
