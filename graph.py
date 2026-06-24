"""
Builds and compiles the LangGraph workflow.
(Exact structure from notebook Cell 9.)
"""

from langgraph.graph import StateGraph, END

from state import State
from agents.nodes import (
    triage_agent,
    handle_technical,
    handle_billing,
    handle_general,
    escalate,
    route_query,
    route_after_handler
)
workflow = StateGraph(State)

workflow.add_node("triage_agent", triage_agent)

workflow.add_node("handle_technical", handle_technical)
workflow.add_node("handle_billing", handle_billing)
workflow.add_node("handle_general", handle_general)
workflow.add_node("escalate", escalate)

workflow.add_conditional_edges(
    "triage_agent",
    route_query,
    {
        "handle_technical": "handle_technical",
        "handle_billing": "handle_billing",
        "handle_general": "handle_general",
        "escalate": "escalate",
    },
)

workflow.add_conditional_edges(
    "handle_technical",
    route_after_handler,
    {"escalate": "escalate", "end": END},
)
workflow.add_conditional_edges(
    "handle_billing",
    route_after_handler,
    {"escalate": "escalate", "end": END},
)
workflow.add_conditional_edges(
    "handle_general",
    route_after_handler,
    {"escalate": "escalate", "end": END},
)
workflow.add_edge("escalate", END)

workflow.set_entry_point("triage_agent")

app = workflow.compile()


def save_graph_image(path: str = "graph.png") -> None:
    """Optional: visualize the graph (same as notebook Cell 11)."""
    from langchain_core.runnables.graph import MermaidDrawMethod

    png_bytes = app.get_graph().draw_mermaid_png(draw_method=MermaidDrawMethod.API)
    with open(path, "wb") as f:
        f.write(png_bytes)
