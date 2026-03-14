from langgraph.graph import StateGraph, START, END
from typing import TypedDict, Annotated
import operator
from langchain_core.messages import BaseMessage, HumanMessage, AIMessage

from agents import create_supervisor_agent, create_research_agent, create_summarizer_agent
from tools import search_wikipedia_tool
from langgraph.prebuilt import ToolNode

# We store our conversation history in the state
class MultiAgentState(TypedDict):
    messages: Annotated[list[BaseMessage], operator.add]
    next_agent: str

def create_multi_agent_graph(llm):
    # 1. Instantiate the workers
    tools = [search_wikipedia_tool]
    supervisor_runnable = create_supervisor_agent(llm)
    researcher_runnable = create_research_agent(llm, tools)
    summarizer_runnable = create_summarizer_agent(llm)
    tool_node = ToolNode(tools)

    # 2. Define the Nodes
    # Supervisor node sets the "next_agent" flag in our state
    def supervisor_node(state: MultiAgentState):
        decision = supervisor_runnable(state["messages"])
        content = decision.content.strip().replace("'", "").replace('"', '')
        print(f"\n[Supervisor Route Decision] --> {content}")
        return {"next_agent": content}

    # Researcher node uses the research prompt and adds its thought
    def researcher_node(state: MultiAgentState):
        decision = researcher_runnable(state["messages"])
        print("\n[Researcher Node] Running...")
        return {"messages": [decision]}

    # Summarizer node finalizes the answer
    def summarizer_node(state: MultiAgentState):
        decision = summarizer_runnable(state["messages"])
        print("\n[Summarizer Node] Running...")
        return {"messages": [decision]}

    # Routing logic
    def route_supervisor(state: MultiAgentState):
        target = state.get("next_agent", "FINISH")
        if target == "researcher":
            return "researcher"
        elif target == "summarizer":
            return "summarizer"
        else:
            return END

    # This routes the researcher either to the tool (if it decided to search) or back to supervisor
    def route_researcher(state: MultiAgentState):
        last_message = state["messages"][-1]
        if hasattr(last_message, "tool_calls") and len(last_message.tool_calls) > 0:
            return "tools"
        # If the tools are done or it didn't call any tools, hand back to supervisor
        return "supervisor"

    # 3. Build the graph layout
    workflow = StateGraph(MultiAgentState)

    # Add all nodes
    workflow.add_node("supervisor", supervisor_node)
    workflow.add_node("researcher", researcher_node)
    workflow.add_node("summarizer", summarizer_node)
    workflow.add_node("tools", tool_node)

    # Add edges to connect the nodes
    workflow.add_edge(START, "supervisor")
    
    # Conditional edge out of supervisor: which agent does it pass work to?
    workflow.add_conditional_edges("supervisor", route_supervisor, {
        "researcher": "researcher",
        "summarizer": "summarizer",
        END: END
    })
    
    # Conditional edge out of researcher: Does it use tools or go back?
    workflow.add_conditional_edges("researcher", route_researcher, {
        "tools": "tools",
        "supervisor": "supervisor"
    })
    
    # Tools always return to the researcher
    workflow.add_edge("tools", "researcher")
    
    # Summarizer always signifies the end of the process, hands back to supervisor to verify
    workflow.add_edge("summarizer", "supervisor")

    app = workflow.compile()
    return app
