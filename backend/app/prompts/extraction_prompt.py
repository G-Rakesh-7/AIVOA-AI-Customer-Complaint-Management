"""Prompt for Node 1: pulling structured fields out of raw complaint text."""

SYSTEM_PROMPT = (
    "You are a pharmaceutical QA assistant. Extract structured data from "
    "customer complaint text. Respond with ONLY valid JSON, no markdown "
    "fences, no commentary."
)


def build_user_prompt(raw_text: str) -> str:
    return f"""
Extract these fields as JSON keys: complaint_source, customer_name,
product_name, product_strength, batch_number, affected_quantity,
manufacturing_date, expiry_date, originating_site_block, impacted_npm,
complaint_category.
Use null for anything not mentioned in the text.

Complaint text:
{raw_text}
"""
