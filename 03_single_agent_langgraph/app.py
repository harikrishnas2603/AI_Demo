import os
import sys
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage

from tools import all_tools
from graph import create_agent_graph

load_dotenv(dotenv_path="../.env")

def main():
    print("=== Single Agent Demo (LangGraph) ===")
    
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        print("Error: Missing GROQ_API_KEY")
        sys.exit(1)

    # Initialize the LLM
    try:
        # Use a slightly more capable model to ensure tool usage works perfectly
        llm = ChatGroq(model="llama3-70b-8192", api_key=api_key)
    except Exception as e:
        print(f"Failed to initialize: {e}")
        sys.exit(1)

    print("Building Agent Workflow Graph...")
    app = create_agent_graph(llm, all_tools)
    
    print("Bot initialized! Type 'exit' to quit.\n")

    while True:
        user_input = input("You: ")
        if user_input.lower().strip() == "exit":
            print("Goodbye!")
            break
        if not user_input.strip():
            continue

        print("\n[Starting Agent Loop]")
        
        # In a real app we'd maintain message history securely
        # Here we just send the new request as a brand new conversation
        messages = [HumanMessage(content=user_input)]
        
        # We stream the events so students can see "nodes" in action
        for event in app.stream({"messages": messages}):
            for node_name, node_output in event.items():
                print(f"[Finished Running Node: {node_name}]")
                last_message = node_output["messages"][-1]
                
                # If the agent wants to call a tool, it outputs tool_calls instead of content
                if getattr(last_message, "tool_calls", None):
                    for call in last_message.tool_calls:
                        print(f"  -> Requested Tool: {call['name']} and args: {call['args']}")
        
        print("\n[Run Finished]")
        # To get the final output, we extract the very last message in the state
        # app.invoke returns the final state directly without streaming events
        # But since we streamed, we can just grab the final message from the latest event
        # Wait, the stream loop ended, so last_message is our final answer
        if not getattr(last_message, "tool_calls", None):
           print(f"AI Final Answer: {last_message.content}\n")

if __name__ == "__main__":
    main()
