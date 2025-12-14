from langgraph.graph import StateGraph, END
from typing import TypedDict
from agent.router import detect_intent
from tools.search_books import search_books_tool
from tools.cart import add_cart_item, view_cart_tool
from tools.recommend import recommend_books


class AgentState(TypedDict):
    user_id: str
    message: str
    intent: str
    response: str


async def router_node(state: AgentState):
    state["intent"] = detect_intent(state["message"])
    return state


async def search_node(state: AgentState):
    state["response"] = await search_books_tool(state["message"])
    return state


async def add_cart_node(state: AgentState):
    state["response"] = await add_cart_item(state["user_id"], 1)
    return state


async def view_cart_node(state: AgentState):
    state["response"] = await view_cart_tool(state["user_id"])
    return state


async def recommend_node(state: AgentState):
    state["response"] = await recommend_books(state["user_id"])
    return state


async def out_scope_node(state: AgentState):
    state["response"] = "Tôi chỉ là trợ lý hỗ trợ cửa hàng sách."
    return state


def build_graph():
    graph = StateGraph(AgentState)

    graph.add_node("router", router_node)
    graph.add_node("search", search_node)
    graph.add_node("add_cart", add_cart_node)
    graph.add_node("view_cart", view_cart_node)
    graph.add_node("recommend", recommend_node)
    graph.add_node("out_scope", out_scope_node)

    graph.set_entry_point("router")

    graph.add_conditional_edges(
        "router",
        lambda s: s["intent"],
        {
            "search": "search",
            "add_to_cart": "add_cart",
            "view_cart": "view_cart",
            "recommend": "recommend",
            "out_of_scope": "out_scope",
        }
    )

    # ✅ MỖI NODE PHẢI ĐI TỚI END
    graph.add_edge("search", END)
    graph.add_edge("add_cart", END)
    graph.add_edge("view_cart", END)
    graph.add_edge("recommend", END)
    graph.add_edge("out_scope", END)

    return graph.compile()
