from langgraph.graph import StateGraph

from src.assistant.agents import AGENTS

from .edges import connect_edges
from .nodes import AGENT_NODES
from .nodes.approval_node import approval_node
from .nodes.context_node import validate_context
from .nodes.final_response import final_response
from .nodes.supervisor import supervisor
from .state import AgentState


def build_graph(checkpointer):
    graph = StateGraph(AgentState)
    graph.add_node("context", validate_context)
    graph.add_node("supervisor", supervisor)
    for name, node in AGENT_NODES.items():
        graph.add_node(name, node)
    graph.add_node("approval", approval_node(AGENTS))
    graph.add_node("final", final_response)
    connect_edges(graph, AGENT_NODES)
    return graph.compile(checkpointer=checkpointer)
