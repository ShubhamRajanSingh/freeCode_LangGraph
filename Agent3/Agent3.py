from typing import Dict, List, TypedDict
from langgraph.graph import StateGraph
from IPython.display import Image , display

class AgentState(TypedDict):
    name: str
    age: str
    final: str

def first_node(state: AgentState) -> AgentState:
    """This is the first node"""
    state["final"] = f"Hi {state['name']}"
    return state

def second_node(state: AgentState) -> AgentState:
    """This is the second node"""
    state["final"] = f"{state['final']} , your age is {state['age']}"
    return state

graph = StateGraph(AgentState)

graph.add_node("first_node", first_node)
graph.add_node("second_node", second_node)

graph.set_entry_point("first_node")
graph.set_finish_point("second_node")
graph.add_edge("first_node", "second_node")

app = graph.compile()

with open("Agent3/graph.png", "wb") as f:
    f.write(app.get_graph().draw_mermaid_png())

result = app.invoke({"age":25, "final":"","name":"Shubham"})

print(result["final"])