# 02 - Simple RAG over PDF

## What is RAG?
Retrieval-Augmented Generation (RAG) is a technique that gives an LLM an open-book test. Instead of answering from internal internet knowledge, it searches a local database of your documents, finds the most relevant paragraphs, and pastes them into its prompt before answering.

## Difference between an LLM Bot and RAG
- **Simple Bot:** Relies ONLY on its training data.
- **RAG:** Your data is explicitly attached to the prompt.

## How it works (The Flow)
**1. Setup (Done Once):**
PDF -> Chunks (paragraphs) -> Embeddings (lists of numbers representing meaning) -> Vector Database (FAISS)

**2. Query (Every Question):**
User Question -> Search DB for closest matching paragraphs -> Combine them with prompt -> Groq LLM -> Output

## Setup Steps
1. Make sure you installed dependencies in the root: `pip install -r requirements.txt`
2. Make sure you have the `.env` file at the root.
3. Place any small PDF inside the `sample_data/` folder. For example, a 1-page resume or a small Wikipedia article PDF. Let's call it `sample.pdf`.

## Run Command
Navigate to this folder and run the app:
```bash
cd 02_simple_rag_pdf
python app.py
```

## Sample Prompts to Try
If your PDF is about "Artificial Intelligence", try asking:
1. `What is Artificial Intelligence based on the document?`
2. `List the core components mentioned in the PDF.`
3. `Who authored the PDF?`
