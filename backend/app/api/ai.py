"""
The AI analysis endpoint — the LangGraph entry point. Takes raw complaint
text (pasted or from /upload), runs it through the pipeline, returns the
structured JSON the frontend uses to auto-fill the form + AI Copilot panel.
"""

import logging
from fastapi import APIRouter, HTTPException
from app.database.schemas import ComplaintAnalyzeRequest
from app.graph.workflow import build_pipeline

logger = logging.getLogger(__name__)
router = APIRouter()

# Built once at import time and reused across requests — rebuilding the
# graph on every call would be wasteful, it has no per-request state.
pipeline = build_pipeline()


@router.post("/analyze")
def analyze_complaint(payload: ComplaintAnalyzeRequest):
    try:
        result = pipeline.invoke({"raw_text": payload.raw_text})
        return result["final_output"]
    except ValueError as e:
        # Raised by groq_service when the model returns malformed JSON
        raise HTTPException(status_code=502, detail=str(e))
    except Exception as e:
        logger.error(f"Analysis pipeline failed: {e}")
        raise HTTPException(status_code=500, detail="AI analysis failed. Please try again.")
