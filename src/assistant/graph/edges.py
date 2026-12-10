from langgraph.graph import END, START

from .routing import after_agent, after_supervisor


def connect_edges(graph, agent_names):
    graph.add_edge(START, "context")
    graph.add_edge("context", "supervisor")
    graph.add_conditional_edges("supervisor", after_supervisor, [*agent_names, "final"])
    for name in agent_names:
        graph.add_conditional_edges(name, after_agent, ["approval", "supervisor"])
    graph.add_edge("approval", "supervisor")
    graph.add_edge("final", END)
