import os
import sys
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate

# Load the ingestion utility we wrote
from utils import ingest_pdf

load_dotenv(dotenv_path="../.env")

def main():
    print("=== Simple RAG Demo ===")
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        print("Error: Missing GROQ_API_KEY")
        sys.exit(1)

    pdf_path = "sample_data/sample.pdf"
    
    # Let's ensure the user actually put a PDF there
    if not os.path.exists(pdf_path):
        print(f"Error: Could not find {pdf_path}")
        print("Please place a simple PDF file in 'sample_data/sample.pdf' before running.")
        sys.exit(1)

    # 1. Ingest PDF and create a local Vector Database
    print("\n--- Phase 1: Ingestion ---")
    vector_store = ingest_pdf(pdf_path)
    retriever = vector_store.as_retriever(search_kwargs={"k": 2}) # Top 2 chunks
    print("--- Phase 1 Complete ---\n")

    # 2. Setup the LLM and the RAG Prompt
    llm = ChatGroq(model="llama3-8b-8192", api_key=api_key)
    
    # We define a custom prompt that includes the 'context' and the 'question'
    prompt_template = """You are a helpful assistant. Use the following context to answer the user's question. 
If you don't know the answer based on the context, just say you don't know. Do not guess.

CONTEXT:
{context}

QUESTION:
{question}

ANSWER:"""
    
    print("\nBot initialized successfully! Type 'exit' to quit.\n")
    while True:
        user_input = input("You: ")
        if user_input.lower().strip() == "exit":
            print("Goodbye!")
            break
        if not user_input.strip(): continue
        
        # 3. Retrieve relevant chunks based on the user question
        print("\n[Retrieving matching text from PDF...]")
        retrieved_docs = retriever.invoke(user_input)
        
        # Show exactly what we found so students understand
        print("[Found these chunks]:")
        for i, doc in enumerate(retrieved_docs):
            print(f"  Chunk {i+1}: '{doc.page_content[:150]}...'")
        print("\n")

        # 4. Extract text from the retrieved Document objects
        context_text = "\n\n".join([doc.page_content for doc in retrieved_docs])
        
        # 5. Build the final prompt
        final_prompt = prompt_template.format(context=context_text, question=user_input)
        
        # 6. Call the LLM with the context included
        response = llm.invoke(final_prompt)
        print(f"AI: {response.content}\n")

if __name__ == "__main__":
    main()
