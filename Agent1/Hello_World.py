from typing import Dict, TypedDict
from langgraph.graph import StateGraph
from IPython.display import Image , display


class AgentState(TypedDict):
    message : str

def greeting_node(state: AgentState) -> AgentState:
    """Simple Node that adds a greeting message"""
    state['message'] = "Hey " + state['message'] + ", how is the day going?"
    return state

graph = StateGraph(AgentState)

graph.add_node("greeter", greeting_node)

graph.set_entry_point("greeter")
graph.set_entry_point("greeter")

app = graph.compile()
# display(app.get_graph().draw_mermaid_png())

with open("graph.png", "wb") as f:
    f.write(app.get_graph().draw_mermaid_png())

result = app.invoke({"message":"Shubham"})

print(result["message"])
