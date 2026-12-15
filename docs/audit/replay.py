"""Synthetic parallel failure. The list models effects outside graph state."""
from operator import add
from typing import Annotated, TypedDict
from importlib.metadata import version

from langgraph.checkpoint.memory import InMemorySaver
from langgraph.graph import END, START, StateGraph


class State(TypedDict):
    done: Annotated[list[str], add]


def run(saved):
    effects = []

    def left(state):
        effects.append("left")
        return {"done": ["left"]}

    def right(state):
        effects.append("right")
        if effects.count("right") == 1:
            raise ValueError("after effect")
        return {"done": ["right"]}

    graph = StateGraph(State)
    for node in (left, right):
        graph.add_node(node)
        graph.add_edge(START, node.__name__)
    graph.add_edge(["left", "right"], END)
    app = graph.compile(checkpointer=InMemorySaver() if saved else None)
    config = {"configurable": {"thread_id": "example"}}
    try:
        app.invoke({"done": []}, config)
    except ValueError as exc:
        assert str(exc) == "after effect"
    else:
        raise AssertionError("missing fault")
    result = app.invoke(None if saved else {"done": []}, config)
    print("checkpoint", saved, "external", sorted(effects), "state", sorted(result["done"]))
    assert sorted(result["done"]) == ["left", "right"]
    assert effects.count("right") == 2
    assert effects.count("left") == (1 if saved else 2)


if __name__ == "__main__":
    print(version("langgraph"))
    run(False)
    run(True)
