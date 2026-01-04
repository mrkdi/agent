from __future__ import annotations

from typing import TypedDict

from langgraph.graph import END, START, StateGraph


class State(TypedDict):
    messages: list[str]


def add_greeting(state: State) -> State:
    return {"messages": [*state["messages"], "你好，我是LangGraph示例。"]}


def add_question(state: State) -> State:
    return {"messages": [*state["messages"], "你想让我帮你做什么？"]}


def build_app():
    graph = StateGraph(State)

    graph.add_node("add_greeting", add_greeting)
    graph.add_node("add_question", add_question)

    graph.add_edge(START, "add_greeting")
    graph.add_edge("add_greeting", "add_question")
    graph.add_edge("add_question", END)

    return graph.compile()


graph = build_app()
