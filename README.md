# AI Demos for College Juniors

This repository provides a step-by-step educational journey to learn about AI application development, from a simple chat bot to complex multi-agent architectures.

## Learning Path

1. **01_simple_llm_bot**: The fundamental building block. Connect to an LLM using an API and build a basic chat loop.
2. **02_simple_rag_pdf**: Making the LLM aware of your data. Extracting text, embedding it, and retrieving relevant information to ground the LLM's responses.
3. **03_single_agent_langgraph**: Giving the LLM hands. Using a state graph to allow an LLM to decide when and how to use external tools (like a calculator or document search).
4. **04_multi_agent_langgraph**: Teamwork. Using multiple specialized LLM agents (supervisor, researcher, summarizer) cooperating to solve a complex query using LangGraph.
5. **05_multi_agent_adk**: Alternative Agentic Design. Implementing a similar multi-agent workflow using an Agent Development Kit (ADK) style framework to show orchestration patterns.

## Repository Setup

1. Make sure you have Python 3.10+ installed.
2. Clone this repository.
3. Create a python virtual environment (recommended):
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows use `venv\Scripts\activate`
   ```
4. Install all requirements:
   ```bash
   pip install -r requirements.txt
   ```
5. Get an API key from [Groq](https://console.groq.com/keys).
6. Copy `.env.example` to `.env` in the root folder, and add your API key:
   ```env
   GROQ_API_KEY=gsk_your_key_here
   ```

## Folder-Wise Summary
* `01_simple_llm_bot/`: Run a direct, stateless LLM conversation.
* `02_simple_rag_pdf/`: Run a script that reads a PDF and answers questions about it.
* `03_single_agent_langgraph/`: Run a tool-using agent that loops until it solves the user's request.
* `04_multi_agent_langgraph/`: Run a graph of distinct agents passing work between each other.
* `05_multi_agent_adk/`: Run an object-oriented multi-agent orchestration setup.

## How to demo this to juniors

1. **Start simple:** Open `01_simple_llm_bot/app.py` first. Show them that it's just an API call with a string in and a string out. Dispel the magic early.
2. **Show the limitation:** Ask the simple bot about a very specific, recent, or private document. It will fail or hallucinate. This is your transition to level 2.
3. **Introduce RAG:** Show `02_simple_rag_pdf/app.py` and print the "Chunks retrieved:". Let the students see that we are just copying and pasting text into the prompt behind the scenes.
4. **Introduce Agents:** Ask the bot "What is 1523 * 892?". Show it might struggle or we might want exact math. Open `03_single_agent_langgraph`. Show how the LLM outputs a "Tool Call" instead of text, and the python code executes it.
5. **Scale Up:** For Levels 4 and 5, explain that as tasks get harder, an LLM gets confused if you give it too many instructions at once. By splitting tasks (Manager, Researcher, Writer), each prompt stays simple and focused.

## Concept Comparison

| Concept | What it is | Analogy |
|---------|------------|---------|
| **Simple Bot** | Direct Q&A with an AI model | A smart student taking a closed-book test. |
| **RAG** | Searching a database, then giving results to the AI | An open-book test where the student can look up facts. |
| **Single Agent** | AI with access to tools (calculator, web search) | A student given a laptop, calculator, and a specific task. |
| **Multi-Agent** | Multiple specialized AI instances working together | A project group: a manager, a researcher, and a writer collaborating. |
