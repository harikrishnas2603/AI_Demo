# 05 - Google ADK Style Multi-Agent Framework

## What is ADK in simple words?
An "Agent Development Kit" (ADK) style architecture is an object-oriented way of building AI Teams. 
Instead of defining a massive flowchart graph (like LangGraph), you define `Agent` objects.
You write a `Coordinator` function that explicitly calls each Agent exactly when needed using simple python if/else statements.

## How this differs from LangGraph
- **LangGraph**: Defines a math-like graph where Nodes automatically hand off to each other based on rules (`add_edge`, `add_conditional_edges`).
- **ADK-style**: Relies on explicit Python loops (`if agent says 'x': next_agent.run()`). It is more intuitive for standard object-oriented programmers and allows swapping out the underlying LLM engine without changing the graph rules.

## Why this is still a multi-agent system
Even though there's no complex framework library, it still uses multiple distinct personas (Coordinator, Researcher, Responder) with separate system prompts to break down a problem cooperatively.

## Run Instructions
1. Make sure you installed dependencies: `pip install -r requirements.txt`
2. Ensure you have your `.env` configured inside the root folder.
3. Open a terminal in this folder and run:
   ```bash
   cd 05_multi_agent_adk
   python app.py
   ```

## Sample Prompts to Try
Try testing how the Coordinator routes traffic:
1. "Who won the World Cup in 2022?" -> Will route to `RESEARCH` before `RESPOND`.
2. "How are you doing today?" -> Will skip research and route to `RESPOND`.
3. "Are apples fruits?" -> Will likely route to `RESPOND` directly, or `RESEARCH` if it deems it necessary.
