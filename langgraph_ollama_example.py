import operator
from typing import Annotated, TypedDict, List
from langchain_core.messages import BaseMessage, HumanMessage, AIMessage
from langchain_ollama import ChatOllama
from langgraph.graph import StateGraph, END

# 1. Define the agent state
class AgentState(TypedDict):
    messages: Annotated[List[BaseMessage], operator.add]

# 2. Define the graph nodes
# 2.1 Main node that calls the LLM
def call_model(state: AgentState):
    """Main node that calls the LLM."""
    print("---CALLING MODEL---")
    response = llm.invoke(state["messages"])
    return {"messages": [response]}

# 2.2 Tool node (mock)
def call_tool(state: AgentState):
    """Simulated tool node."""
    print("---USING TOOL---")
    tool_response = HumanMessage(
        content="The latest report indicates a 15% increase in market share. What should I do next?",
        name="tool_output"
    )
    return {"messages": [tool_response]}

# 3. Conditional logic to decide the next step
def should_continue(state: AgentState) -> str:
    """
    Decides the next step. If the last LLM message includes 'search',
    calls the tool. Otherwise, ends the process.
    """
    print("---ASSESSING NEXT STEP---")
    last_message = state["messages"][-1]
    if isinstance(last_message, AIMessage) and "search" in last_message.content.lower():
        print("DECISION: Use Tool")
        return "tool"
    else:
        print("DECISION: End")
        return END

# 4. Build the state graph
# Make sure Ollama is running with the 'llama3' model pulled.
# ollama pull llama3
llm = ChatOllama(model="llama3", temperature=0)

# Define the workflow using StateGraph
workflow = StateGraph(AgentState)
workflow.add_node("agent", call_model)
workflow.add_node("tool", call_tool)
workflow.set_entry_point("agent")
workflow.add_conditional_edges(
    "agent",
    should_continue,
    {"tool": "tool", END: END},
)
workflow.add_edge("tool", "agent")
app = workflow.compile()

# 5. Run the graph with examples

def print_message_output(output):
    """
    Pretty print the output for the user, showing only the message content in a readable way.
    """
    messages = output.get('messages', [])
    for msg in messages:
        role = msg.__class__.__name__
        print(f"[{role}]\n{msg.content}\n")

## EXAMPLE 1: Agent decides to end immediately
inputs_1 = {"messages": [HumanMessage(content="What is the weather in Madrid?")]}
for output in app.stream(inputs_1, {"recursion_limit": 5}):
    for key, value in output.items():
        print(f"Output from node '{key}':\n---")
        print_message_output(value)
        print("---\n")

## EXAMPLE 2: Agent decides to use a tool 
inputs_2 = {"messages": [HumanMessage(content="I need the latest market report. Can you perform a search?")]}
for output in app.stream(inputs_2, {"recursion_limit": 5}):
    for key, value in output.items():
        print(f"Output from node '{key}':\n---")
        print_message_output(value)
        print("---\n")