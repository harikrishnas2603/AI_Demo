import os
import sys
from dotenv import load_dotenv
from langchain_core.messages import HumanMessage

from tools import adk_wikipedia_search
from agents import setup_adk_agents

load_dotenv(dotenv_path="../.env")

def adk_loop(user_input: str, api_key: str):
    coordinator, researcher, responder = setup_adk_agents(api_key)
    
    # 1. The Coordinator decides the path
    print("[Coordinator Agent] Analyzing request...")
    history = [HumanMessage(content=user_input)]
    decision = coordinator.run(history).content.strip()
    
    context = ""
    print(f"[Coordinator Agent] Decision: {decision}")

    # 2. Researcher acts if needed
    if decision == "RESEARCH":
        print("[Retrieval/Research Agent] Sourcing facts...")
        research_output = researcher.run(history)
        
        # Manually extract the tool call to keep the ADK loop transparent
        if hasattr(research_output, "tool_calls") and research_output.tool_calls:
            for call in research_output.tool_calls:
                # We hardcode the execution logic to avoid massive frameworks
                if call["name"] == "adk_wikipedia_search":
                    context = adk_wikipedia_search(call["args"].get("query", ""))
        else:
            context = research_output.content
            
        print(f"[Retrieval/Research Agent] Found Facts: {context[:100]}...")

    # 3. Response Agent always gives the final answer
    print("[Response Agent] Formulating final answer...")
    final_output = responder.run(history, context=context)
    
    return final_output.content

def main():
    print("=== Multi-Agent Demo (Google ADK-Style Architecture) ===")
    
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        print("Error: Missing GROQ_API_KEY")
        sys.exit(1)

    print("ADK Orchestrator ready! Type 'exit' to quit.\n")

    while True:
        user_input = input("You: ")
        if user_input.lower().strip() == "exit":
            print("Goodbye!")
            break
        if not user_input.strip(): continue
        
        print("\n--- Starting Orchestration ---")
        answer = adk_loop(user_input, api_key)
        print(f"\nFinal Answer: {answer}\n")

if __name__ == "__main__":
    main()
