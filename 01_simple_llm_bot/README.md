# 01 - Simple LLM Bot

## What is a Simple LLM Bot?
A simple LLM (Large Language Model) bot is the most basic way to interact with an AI model. You send a text prompt to the API, the model processes it, and it sends back a text response. It has no memory of past turns, no access to your personal files, and no ability to browse the internet.

## How it works (The Flow)
**Input (User Question) -> Sent to Groq via API -> Output (LLM Answer)**

## Setup Steps
1. Open terminal in the root of the project (`ai-demos/`).
2. Make sure you installed the dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Make sure you created a `.env` file with `GROQ_API_KEY=gsk_your_key_here`.

## Run Command
Navigate to this folder and run the app:
```bash
cd 01_simple_llm_bot
python app.py
```

## Sample Prompts to Try
Try typing these into the terminal when the bot is running:
1. `Explain black holes to a 5-year old.`
2. `Write a haiku about Python programming.`
3. `What is the capital of France?`
4. `exit` (to quit)
