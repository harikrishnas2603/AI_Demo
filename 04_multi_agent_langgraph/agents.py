from langchain_core.prompts import PromptTemplate
from langchain_core.messages import HumanMessage, SystemMessage

def create_supervisor_agent(llm):
    """
    The Supervisor acts as a Router. It takes the user's message and decides
    whether to route to 'researcher' or 'summarizer'.
    """
    prompt = """You are a supervisor managing a conversation. 
You must decide the next agent to act.
The available agents are:
- 'researcher': Use this if the user needs facts looked up.
- 'summarizer': Use this to provide a final response strictly after research is done, or if it's a casual chat.
- 'FINISH': If the conversation is complete and the user is answered.

Return ONLY the NAME of the next agent or FINISH. No other text."""
    
    # We create a simple function that invokes the LLM with the supervisor prompt
    def supervisor(messages):
        # We append our system instruction manually
        full_messages = [SystemMessage(content=prompt)] + messages
        response = llm.invoke(full_messages)
        return response
    return supervisor

def create_research_agent(llm, tools):
    """
    The Researcher has tools bound to it and knows about Wikipedia.
    """
    system_prompt = SystemMessage(content="You are a meticulous researcher. Use the Wikipedia tool to find facts. After retrieving the facts, output the results clearly.")
    llm_with_tools = llm.bind_tools(tools)
    
    def researcher(messages):
        full_messages = [system_prompt] + messages
        response = llm_with_tools.invoke(full_messages)
        return response
        
    return researcher

def create_summarizer_agent(llm):
    """
    The Summarizer is the final step. It formats the text nicely.
    """
    system_prompt = SystemMessage(content="You are a writer summarizing raw research notes into a friendly, clear, beginner-friendly sentence. Address the user directly.")
    
    def summarizer(messages):
        full_messages = [system_prompt] + messages
        response = llm.invoke(full_messages)
        return response
        
    return summarizer
