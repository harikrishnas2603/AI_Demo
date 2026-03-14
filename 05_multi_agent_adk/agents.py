from typing import List, Dict, Any, Callable
from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage, SystemMessage
from tools import adk_wikipedia_search

# ---------------------------------------------------------
# ADK Base Interface
# ---------------------------------------------------------
class AdkAgent:
    """
    In an ADK-style architecture, an Agent is typically a self-contained unit 
    with a specific system prompt, tools, and an interface to run().
    """
    def __init__(self, name: str, role_description: str, llm: ChatGroq, tools: List[Callable] = None):
        self.name = name
        self.role_description = role_description
        self.llm = llm
        self.tools = tools or []
        
        # We bind standard python functions if any tools exist
        # This isolaton lets us swap the LLM engine easily by replacing this class
        if self.tools:
            # Langchain allows binding python functions as tools natively
            self.llm_engine = self.llm.bind_tools(self.tools)
        else:
            self.llm_engine = self.llm

    def run(self, history: List[Any], context: str = "") -> Any:
        # Provide the Agent with its specific persona
        system_content = f"You are {self.name}. {self.role_description}\nContext: {context}"
        messages = [SystemMessage(content=system_content)] + history
        response = self.llm_engine.invoke(messages)
        return response

# ---------------------------------------------------------
# Specific Agents Implementation
# ---------------------------------------------------------

def setup_adk_agents(api_key: str):
    """
    We initialize our 3 personas. 
    Notice how clean and separated this setup is compared to LangGraph's nodes.
    """
    llm = ChatGroq(model="llama3-70b-8192", api_key=api_key)
    
    coordinator = AdkAgent(
        name="Coordinator",
        role_description="You route user requests. Answer with exactly one word: 'RESEARCH' if they need facts, 'RESPOND' if they just need a friendly chat or final formatting. No other text.",
        llm=llm
    )
    
    researcher = AdkAgent(
        name="Researcher",
        role_description="You search Wikipedia using your tool to gather facts. Provide just the raw facts you discover.",
        llm=llm,
        tools=[adk_wikipedia_search]
    )
    
    responder = AdkAgent(
        name="Responder",
        role_description="You formulate final polite answers using the provided Context. Be brief, educational, and friendly. Do not use tools.",
        llm=llm
    )
    
    return coordinator, researcher, responder
