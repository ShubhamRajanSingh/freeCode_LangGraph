from typing import Dict, List, TypedDict
from langchain_core.messages import HumanMessage
from langchain_ollama import OllamaLLM
from langgraph.graph import StateGraph, START, END
from IPython.display import Image , display
from dotenv import load_dotenv

load_dotenv()

class AgentState(TypedDict):
    messages : List[HumanMessage]

llm = OllamaLLM(model="llama3:8b")

def chat_agent(state: AgentState) -> AgentState:
    """Simple Chat Agent"""
    response = llm.invoke(state["messages"])
    print(response)
    return state

graph = StateGraph(AgentState)

graph.add_node("chat_agent", chat_agent)
graph.add_edge(START, "chat_agent")
graph.add_edge("chat_agent", END)


app = graph.compile()
# display(app.get_graph().draw_mermaid_png())

with open("AI_Agent1/graph.png", "wb") as f:
    f.write(app.get_graph().draw_mermaid_png())
user_input = input("Enter: ")
messages = AgentState(messages = [HumanMessage(content = user_input)])
result = app.invoke(messages)

while user_input != "exit":
    user_input = input("Enter: ")
    messages = AgentState(messages = [HumanMessage(content = user_input)])
    result = app.invoke(messages)