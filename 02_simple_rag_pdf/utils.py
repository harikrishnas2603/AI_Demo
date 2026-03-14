import os
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS

def ingest_pdf(pdf_path: str):
    print(f"Loading PDF: {pdf_path}")
    loader = PyPDFLoader(pdf_path)
    docs = loader.load()
    
    # We chunk the text into smaller pieces.
    # LLMs can't read entire books at once, so we need smaller paragraphs to retrieve.
    print("Chunking document into smaller pieces...")
    text_splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=50)
    chunks = text_splitter.split_documents(docs)
    
    print(f"Created {len(chunks)} text chunks.")
    
    # Embeddings convert text into numbers representing its meaning.
    # We use a simple, fast free local embedding model so we don't pay API costs for ingestion.
    print("Generating embeddings and creating local vector store (FAISS)...")
    embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")
    
    vector_store = FAISS.from_documents(chunks, embeddings)
    print("Vector store created successfully!")
    
    return vector_store
