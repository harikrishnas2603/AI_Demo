# 04 - Multi-Agent System using LangGraph

## What is a Multi-Agent System?
Why have one AI try to do everything (plan, research, write) when you can have a team of specialized AI agents? A Multi-Agent system breaks a big problem into smaller pieces and hands them to different personas.

## Why use Multiple Agents?
- **Focus**: Each agent has one simple job (e.g. "Only write summaries") which reduces hallucinations.
- **Coordination**: A Supervisor or Router agent ensures tasks don't get lost.
- **Flexibility**: You can easily add a "Database Expert" agent later without rewriting the "Summarizer".

## How it works (The Flow)
**1. User Question -> Supervisor Decision:**
The Supervisor reads the question and decides who should act first.
If it needs facts, it routes to `Researcher`. 
If it's just a friendly greeting, it routes to `Summarizer`.

**2. Researcher -> Tools:**
The Researcher uses `Search Wikipedia` to find facts, and feeds them back to the state.

**3. Summarizer -> Final output:**
The Summarizer takes all the raw text from the state and writes a friendly final answer.

## Setup Steps
1. Make sure you installed dependencies: `pip install -r requirements.txt` (This includes `wikipedia` library).
2. Ensure you have your `.env` configured inside the root folder.

## Run Command
Navigate to this folder and run the app:
```bash
cd 04_multi_agent_langgraph
python app.py
```

## Sample Prompts to Try
1. `What is the plot of the movie Inception?` (Supervisor -> Researcher (Wikipedia) -> Summarizer)
2. `Who is the current CEO of Microsoft?` (Supervisor -> Researcher (Wikipedia) -> Summarizer)
3. `Hello, how are you?` (Supervisor -> Summarizer directly, no tools needed)

## Step-by-Step Execution
When you run this script, watch the console logs carefully. You will see:
1. The `[Supervisor Route Decision]` logging where the traffic goes.
2. The `[Researcher Node]` using the wikipedia tool.
3. The `[Summarizer Node]` formatting the final output.
