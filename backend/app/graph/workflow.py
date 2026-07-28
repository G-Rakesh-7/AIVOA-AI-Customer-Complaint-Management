"""
Builds and compiles the LangGraph StateGraph. This file is purely about
*topology* (which node runs after which) — the actual logic lives in
nodes.py. Add a new AI feature by adding a node function in nodes.py and
one add_node/add_edge pair here.

Graph shape:
  extract_fields -> classify_risk -> generate_summary
                  -> check_completeness -> recommend_capa -> assemble_output
"""

from langgraph.graph import StateGraph, END
from app.graph.state import ComplaintState
from app.graph.nodes import (
    extract_fields, classify_risk, generate_summary,
    check_completeness, recommend_capa, assemble_output,
)


def build_pipeline():
    graph = StateGraph(ComplaintState)

    graph.add_node("extract_fields", extract_fields)
    graph.add_node("classify_risk", classify_risk)
    graph.add_node("generate_summary", generate_summary)
    graph.add_node("check_completeness", check_completeness)
    graph.add_node("recommend_capa", recommend_capa)
    graph.add_node("assemble_output", assemble_output)

    graph.set_entry_point("extract_fields")
    graph.add_edge("extract_fields", "classify_risk")
    graph.add_edge("classify_risk", "generate_summary")
    graph.add_edge("generate_summary", "check_completeness")
    graph.add_edge("check_completeness", "recommend_capa")
    graph.add_edge("recommend_capa", "assemble_output")
    graph.add_edge("assemble_output", END)

    return graph.compile()
