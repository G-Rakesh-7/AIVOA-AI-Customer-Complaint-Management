"""Prompt for Node 3: the formal QMS-style complaint summary."""

SUMMARY_SYSTEM_PROMPT = (
    "You write concise QMS-style complaint summaries. Respond with ONLY "
    "valid JSON, no commentary."
)


def build_summary_prompt(raw_text: str) -> str:
    return f"""
Write a 1-2 sentence formal QMS complaint summary as JSON: {{"summary": "..."}}

Complaint text:
{raw_text}
"""
