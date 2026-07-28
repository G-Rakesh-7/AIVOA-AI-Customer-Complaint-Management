"""
One function per LangGraph node. Each node reads from ComplaintState,
calls groq_service with a prompt from prompts/, and writes its result
back into the state.
"""

import logging
from app.graph.state import ComplaintState
from app.services.groq_service import call_llm
from app.prompts.extraction_prompt import SYSTEM_PROMPT, build_user_prompt
from app.prompts.risk_prompt import (
    RISK_SYSTEM_PROMPT, build_risk_prompt,
    COMPLETENESS_SYSTEM_PROMPT, build_completeness_prompt,
    CAPA_SYSTEM_PROMPT, build_capa_prompt,
)
from app.prompts.summary_prompt import SUMMARY_SYSTEM_PROMPT, build_summary_prompt

logger = logging.getLogger(__name__)


def extract_fields(state: ComplaintState) -> ComplaintState:
    """Node 1: pulls structured fields (product, batch, customer, etc.) out of raw text."""
    logger.info("Running extract_fields node")
    fields = call_llm(SYSTEM_PROMPT, build_user_prompt(state["raw_text"]))
    return {**state, "extracted_fields": fields}


def classify_risk(state: ComplaintState) -> ComplaintState:
    """Node 2: severity + suggested next action, based on the extracted fields."""
    logger.info("Running classify_risk node")
    risk = call_llm(
        RISK_SYSTEM_PROMPT,
        build_risk_prompt(state["raw_text"], state["extracted_fields"]),
    )
    return {**state, "risk_assessment": risk}


def generate_summary(state: ComplaintState) -> ComplaintState:
    """Node 3: a short formal QMS-style summary of the complaint."""
    logger.info("Running generate_summary node")
    result = call_llm(SUMMARY_SYSTEM_PROMPT, build_summary_prompt(state["raw_text"]))
    return {**state, "summary": result.get("summary", "")}


def check_completeness(state: ComplaintState) -> ComplaintState:
    """Bonus feature 1: flags which required fields are still missing."""
    logger.info("Running check_completeness node")
    result = call_llm(
        COMPLETENESS_SYSTEM_PROMPT,
        build_completeness_prompt(state["extracted_fields"]),
    )
    return {**state, "completeness": result}


def recommend_capa(state: ComplaintState) -> ComplaintState:
    """Bonus feature 2: suggests a corrective/preventive action."""
    logger.info("Running recommend_capa node")
    result = call_llm(
        CAPA_SYSTEM_PROMPT,
        build_capa_prompt(state["raw_text"], state["risk_assessment"]),
    )
    return {**state, "capa": result}


def assemble_output(state: ComplaintState) -> ComplaintState:
    """Final node: merges every prior node's output into one flat JSON object
    matching the Complaint DB model / form fields. No LLM call — pure merge."""
    logger.info("Running assemble_output node")
    final = {
        **state["extracted_fields"],
        **state["risk_assessment"],
        "structured_defect_summary": state["summary"],
        "completeness_check": ", ".join(state["completeness"].get("missing_fields", [])) or "None",
        "capa_recommendation": state["capa"].get("recommended_capa", ""),
    }
    return {**state, "final_output": final}
