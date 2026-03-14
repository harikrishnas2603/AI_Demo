# 03 - Single Agent using LangGraph

## What makes this an "Agent"?
Unlike a bot that just chats, an **Agent** acts autonomously in a loop.
You give it tools (like a calculator) and a task.
It thinks: _"Do I know the answer? No. Let me use the calculator to find out."_
It reads the calculator result, thinks again, and finally gives the final answer.

## Difference between a Bot and an Agent
- **Bot**: Input -> Think -> Output
- **Agent**: Input -> Think -> Use Tool -> Get Tool Result -> Think -> Output

## What is LangGraph?
LangGraph is a library that models an AI's behavior as a flowchart (or graph).
Nodes represent Python functions or AI calls. Edges dictate where to go next based on conditions.
This prevents the agent from getting stuck in an infinite loop and provides clear structure.

## The Flow
```
Start -> [Agent Brain] 
          |         |
      (No tool)  (Tool requested)
          |         |
         End     [Tools Node] -> (Back to Agent Brain)
```

## Setup Steps
1. Make sure you installed dependencies: `pip install -r requirements.txt`
2. Ensure you have your `.env` configured inside the root folder.

## Run Command
Navigate to this folder and run the app:
```bash
cd 03_single_agent_langgraph
python app.py
```

## Sample Prompts to Try
Try asking tasks that require the tools written in `tools.py`:
1. `What is 1234 multiplied by 5678?` (Requires Calculator)
2. `What time is it right now?` (Requires Time Tool)
3. `Calculate the square root of 144, then divide by 3.`
4. `Who is the current president of the USA?` (Does not require a tool, so it responds directly)
