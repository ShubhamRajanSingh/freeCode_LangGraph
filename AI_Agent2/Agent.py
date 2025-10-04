from typing import Dict, List, TypedDict, Union
from langchain_core.messages import HumanMessage, AIMessage
from langchain_ollama import OllamaLLM
from langgraph.graph import StateGraph, START, END
from IPython.display import Image , display
from dotenv import load_dotenv

load_dotenv()

class AgentState(TypedDict):
    messages : List[Union[HumanMessage, AIMessage]]

llm = OllamaLLM(model="gemma3:1b")

def chat_agent(state: AgentState) -> AgentState:
    """Simple Chat Agent"""
    response = llm.invoke(state["messages"])
    state["messages"].append(AIMessage(content = response))
    print(f"AI: {response}")
    print(state)
    return state

graph = StateGraph(AgentState)

graph.add_node("chat_agent", chat_agent)
graph.add_edge(START, "chat_agent")
graph.add_edge("chat_agent", END)


app = graph.compile()

with open("AI_Agent2/graph.png", "wb") as f:
    f.write(app.get_graph().draw_mermaid_png())

conversation_history = []
user_input = input("Enter: ")
while user_input != "exit":
    conversation_history.append(HumanMessage(content = user_input))
    messages = AgentState(messages = conversation_history)
    result = app.invoke(messages)
    conversation_history = result["messages"]
    user_input = input("Enter: ")