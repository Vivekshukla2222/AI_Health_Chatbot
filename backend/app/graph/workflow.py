from langgraph.graph import StateGraph
from app.graph.state import HealthState
from app.graph.nodes import (
    analyze_symptoms,
    suggest_conditions,
    general_care,
    safety_layer
)

def build_health_graph():
    graph = StateGraph(HealthState)

    graph.add_node("analyze", analyze_symptoms)
    graph.add_node("conditions", suggest_conditions)
    graph.add_node("care", general_care)
    graph.add_node("safety", safety_layer)

    graph.set_entry_point("analyze")

    graph.add_edge("analyze", "conditions")
    graph.add_edge("conditions", "care")
    graph.add_edge("care", "safety")

    return graph.compile()
