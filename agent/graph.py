from langgraph.graph import StateGraph, END
from agent.state import AgentState
from agent.nodes import (
    retrieve_node,
    qa_node,
    summarize_node,
    linkedin_node,
    reflect_node,
)

# -----------------------------
# Router function (NOT a node)
# -----------------------------
def route(state: AgentState) -> str:
    q = state.question.lower()

    if "summarize" in q or "summary" in q:
        return "summarize"

    if "linkedin" in q or "post" in q:
        return "linkedin"

    return "retrieve"


# -----------------------------
# Graph
# -----------------------------
graph = StateGraph(AgentState)

# ✅ Router node must return dict
graph.add_node("router", lambda state: {})

# ✅ Normal nodes
graph.add_node("retrieve", retrieve_node)
graph.add_node("qa", qa_node)
graph.add_node("summarize", summarize_node)
graph.add_node("linkedin", linkedin_node)
graph.add_node("reflect", reflect_node)

graph.set_entry_point("router")

# ✅ Conditional routing
graph.add_conditional_edges(
    "router",
    route,
    {
        "retrieve": "retrieve",
        "summarize": "summarize",
        "linkedin": "linkedin",
    },
)

# ✅ Linear paths
graph.add_edge("retrieve", "qa")
graph.add_edge("qa", "reflect")

graph.add_edge("summarize", "reflect")
graph.add_edge("linkedin", "reflect")

graph.add_edge("reflect", END)

agent = graph.compile()


def run_agent(question: str):
    result = agent.invoke({"question": question})

    return {
        "answer": result.get("answer", ""),
        "reflection": result.get("reflection", ""),
    }