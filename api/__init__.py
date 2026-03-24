from langgraph.graph import StateGraph, END
from graph.state import ResearchState
from graph.nodes import node_researcher, node_summarizer, node_critic

def build_research_graph():
    graph = StateGraph(ResearchState)

    graph.add_node("researcher", node_researcher)
    graph.add_node("summarizer", node_summarizer)
    graph.add_node("critic", node_critic)

    graph.set_entry_point("researcher")
    graph.add_edge("researcher", "summarizer")
    graph.add_edge("summarizer", "critic")
    graph.add_edge("critic", END)

    return graph.compile()
