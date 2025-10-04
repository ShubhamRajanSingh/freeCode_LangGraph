from typing import Dict, List, TypedDict
import random
from langgraph.graph import StateGraph, START, END
from IPython.display import Image , display

class AgentState(TypedDict):
    name: str
    message: str
    counter: int
    list: List[int]

def greeting_node(state: AgentState) -> AgentState:
    """Simple Node that adds a greeting message"""
    state['message'] = "Hey " + state['name'] + ", how is the day going?"
    return state


def random_gen(state: AgentState) -> AgentState:
    """This node will generate rondom numbers"""
    num = random.randint(1, 100)
    state["list"].append(num)
    state["counter"] = state["counter"] + 1
    return state

def loop_decider(state: AgentState) -> AgentState:
    """This is used to decide the next node"""
    if (state["counter"] > 5):
        return "end_node"
    else :
        return "random_gen"


graph = StateGraph(AgentState)

graph.add_node("greeting_node", greeting_node)
graph.add_node("random_gen", random_gen)
# graph.add_node("decider", lambda state:state)

graph.add_edge(START, "greeting_node")
graph.add_edge("greeting_node", "random_gen")
# graph.add_edge("random_gen", "decider")



graph.add_conditional_edges("random_gen", loop_decider,{"end_node":END, "random_gen":"random_gen"})


app = graph.compile()

with open("Agent5/graph.png", "wb") as f:
    f.write(app.get_graph().draw_mermaid_png())

state = AgentState(name= "Shubham", message ="", counter = 0, list=[])

result = app.invoke(state)

print(result)