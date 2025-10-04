from typing import Dict, List, TypedDict
from langgraph.graph import StateGraph
from IPython.display import Image , display

class AgentState(TypedDict):
    values: List[int]
    name: str
    result: str

def process_val(state: AgentState) -> AgentState:
    """This Function handles multiple diff things"""
    state["result"] = f"Hi there, {state['name']}, Your Sum is {sum(state['values'])}"
    return state

graph = StateGraph(AgentState)

graph.add_node("processor", process_val)

graph.set_entry_point("processor")
graph.set_finish_point("processor")
app = graph.compile()

with open("Agent2/graph.png", "wb") as f:
    f.write(app.get_graph().draw_mermaid_png())

result = app.invoke({"values":[1, 2, 3], "name":"Shubham", "result":""})

print(result["result"])