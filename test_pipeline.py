"""
Standalone sanity check — tests the LangGraph + Groq pipeline directly,
with no FastAPI, no MySQL involved.
"""
import json
from app.graph.workflow import build_pipeline

sample_complaint = """
Apollo Pharmacy reported discolored capsules in Amoxicillin Capsules 500mg.
Batch number AMX240602. Manufacturing date March 2026. Expiry date February 2028.
Affected quantity: 12 capsules.
"""

pipeline = build_pipeline()
result = pipeline.invoke({"raw_text": sample_complaint})

print("--- FINAL OUTPUT ---")
print(json.dumps(result["final_output"], indent=2))