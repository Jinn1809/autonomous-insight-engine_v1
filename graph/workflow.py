from langgraph.graph import StateGraph, END
from memory.short_term import AgentState
from agents import planner, researcher, writer, critic

builder = StateGraph(AgentState)

# Add Nodes
builder.add_node("planner", planner.planner_node)
builder.add_node("researcher", researcher.researcher_node)
builder.add_node("writer", writer.writer_node)
builder.add_node("critic", critic.critic_node)

# Set Entry Point
builder.set_entry_point("planner")

# Add Edges
builder.add_edge("planner", "researcher")
builder.add_edge("researcher", "writer")
builder.add_edge("writer", "critic")

# Conditional Logic
def should_continue(state):
    # If critique is good OR we've revised enough times, stop.
    if "no major issues" in state["critique"].lower() or state["revision_count"] >= 3:
        return END
    return "writer"

builder.add_conditional_edges("critic", should_continue)

graph = builder.compile()
