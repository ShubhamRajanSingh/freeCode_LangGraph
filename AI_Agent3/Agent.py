

from typing import Annotated, Sequence, TypedDict
from dotenv import load_dotenv  
from langchain_core.messages import BaseMessage
from langchain_core.messages import ToolMessage
from langchain_core.messages import SystemMessage
from langchain_ollama import ChatOllama
from langchain_core.tools import tool
from langgraph.graph.message import add_messages
from langgraph.graph import StateGraph, END, START
from langgraph.prebuilt import ToolNode
import logging
logging.basicConfig(level=logging.INFO)

class AgentState(TypedDict):
    messages : Annotated[Sequence[BaseMessage], add_messages]


@tool
def add(a: int, b:int):
    """This is a an addition function which adds two integers"""
    logging.info(f"Adding tool Called")

    return a + b

@tool
def sub(a: int, b:int):
    """This is a an Substraction function which Substracts two integers"""
    logging.info(f"Sub tool Called")

    return a - b

@tool
def multiply(a: int, b:int):
    """This is a an multiplication function which multiply two integers"""
    logging.info(f"Mul tool Called")

    return a - b

tools = [add, sub, multiply]
llm = ChatOllama(model="qwen3:1.7b").bind_tools(tools)

def model_call(state: AgentState) -> AgentState:
    system_message = SystemMessage(content = "You are my AI assistant, plz answer my queries to the best of your abilities.")
    response = llm.invoke([system_message] + state["messages"])
    return {"messages": [response]}

def should_continue(state: AgentState) -> AgentState:
    messages = state["messages"]
    last_message = messages[-1]
    if not last_message.tool_calls:
        return "end"
    else:
        return "continue"

graph = StateGraph(AgentState)

graph.add_node("agents", model_call)

tool_node = ToolNode(tools = tools)
graph.add_node("tools", tool_node)

graph.add_edge(START, "agents")

graph.add_conditional_edges("agents", should_continue, {"end": END, "continue":"tools"})

graph.add_edge("tools", "agents")

app = graph.compile()

with open("AI_Agent3/graph.png", "wb") as f:
    f.write(app.get_graph().draw_mermaid_png())

def print_stream(stream):
    for s in stream:
        message = s["messages"][-1]
        if isinstance(message, tuple):
            print(message)
        else:
            message.pretty_print()

inputs = {"messages": [("user", "Add 40 + 12 and then multiply the result by 6. Also tell me a joke please.")]}
print_stream(app.stream(inputs, stream_mode="values"))