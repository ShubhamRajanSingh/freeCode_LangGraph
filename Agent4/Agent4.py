from typing import Dict, List, TypedDict
from langgraph.graph import StateGraph, START, END
from IPython.display import Image , display

class AgentState(TypedDict):
    num1: int
    op: str
    num2: int
    final: int

def adder(state: AgentState) -> AgentState:
    """This node adds two number"""
    state["final"] = state["num1"] + state["num2"]
    return state

def sub(state: AgentState) -> AgentState:
    """This node sub two number"""
    state["final"] = state["num1"] - state["num2"]
    return state

def decider(state: AgentState) -> AgentState:
    """This node will select the next node of the graph"""
    if state["op"] == "+":
        return "addition_operation"
    elif state["op"] == "-" :
        return "substraction_operation"

graph = StateGraph(AgentState)

graph.add_node("adder", adder)
graph.add_node("sub", sub)
graph.add_node("decider", lambda state:state)

graph.add_edge(START, "decider")


graph.add_conditional_edges("decider", decider,{"addition_operation":"adder", "substraction_operation":"sub"})

graph.add_edge("adder", END)
graph.add_edge("sub", END)
app = graph.compile()

with open("Agent4/graph.png", "wb") as f:
    f.write(app.get_graph().draw_mermaid_png())

result = app.invoke({"num1":25, "op":"-","num2":10, "final":0})

print(result["final"])