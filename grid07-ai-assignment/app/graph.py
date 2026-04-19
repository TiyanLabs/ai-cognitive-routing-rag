from langgraph.graph import StateGraph, END
from typing import TypedDict
from app.tools import mock_searxng_search
from app.personas import personas

class GraphState(TypedDict):
    bot_id: str
    persona: str
    topic: str
    context: str
    post_content: str

def decide(state):
    return {**state, "topic": "AI trends"}

def search(state):
    return {**state, "context": mock_searxng_search.invoke(state["topic"])}

def draft(state):
    return {
        "bot_id": state["bot_id"],
        "topic": state["topic"],
        "post_content": "Generated opinionated post"
    }

builder = StateGraph(GraphState)
builder.add_node("decide", decide)
builder.add_node("search", search)
builder.add_node("draft", draft)

builder.set_entry_point("decide")
builder.add_edge("decide", "search")
builder.add_edge("search", "draft")
builder.add_edge("draft", END)

graph = builder.compile()

def run_graph(bot_id):
    return graph.invoke({"bot_id": bot_id, "persona": personas[bot_id]})