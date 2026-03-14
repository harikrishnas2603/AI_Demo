from langgraph.graph import StateGraph, START, END
from langgraph.prebuilt import ToolNode
from typing import Annotated, TypedDict
import operator
from langchain_core.messages import BaseMessage, HumanMessage

# Define the Agent's State.
# In LangGraph, "state" is the memory passed between nodes.
# We hold a list of messages. The `operator.add` tells LangGraph to append new messages instead of replacing the list.
class AgentState(TypedDict):
    messages: Annotated[list[BaseMessage], operator.add]

def create_agent_graph(llm, tools):
    # 1. Bind tools to the LLM so it knows they exist
    llm_with_tools = llm.bind_tools(tools)
    
    # 2. Define the core intelligence node
    def call_model_node(state: AgentState):
        messages = state["messages"]
        print("\n[Node: LLM] Thinking about next steps...")
        response = llm_with_tools.invoke(messages)
        
        # We wrap the response in a list to append it to the state
        return {"messages": [response]}

    # 3. Define the routing logic
    # This function looks at the LLM's last message to see if it requested a tool
    def should_continue(state: AgentState):
        last_message = state["messages"][-1]
        
        # If the LLM didn't call a tool, we are finished!
        if not last_message.tool_calls:
            return "end"
        
        # Otherwise, go to the tool node
        return "continue"

    # 4. Build the workflow graph
    workflow = StateGraph(AgentState)
    
    # We create two nodes: one for the brain, one for the tools
    workflow.add_node("agent", call_model_node)
    
    # ToolNode is a convenient prebuilt node that executes requested tools
    tool_node = ToolNode(tools)
    workflow.add_node("tools", tool_node)
    
    # Define how they connect
    workflow.add_edge(START, "agent")
    
    # Conditional edge: after 'agent', either go to END or go to 'tools'
    workflow.add_conditional_edges(
        "agent",
        should_continue,
        {
            "continue": "tools",
            "end": END
        }
    )
    
    # After a tool runs, ALWAYS return the result back to the agent
    workflow.add_edge("tools", "agent")
    
    # Compile completes the graph construction
    app = workflow.compile()
    return app
