from langgraph.graph import StateGraph, END
from langgraph_pipeline.state import InteractionState
from langgraph_pipeline.nodes.pipeline_nodes import (
    extraction_node,
    confidence_node,
    review_node
)

def build_graph():

    graph = StateGraph(InteractionState)

    graph.add_node("extract", extraction_node)
    graph.add_node("confidence", confidence_node)
    graph.add_node("review", review_node)

    graph.set_entry_point("extract")

    graph.add_edge("extract", "confidence")
    graph.add_edge("confidence", "review")
    graph.add_edge("review", END)

    return graph.compile()