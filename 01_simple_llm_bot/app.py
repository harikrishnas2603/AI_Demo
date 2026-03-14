import os
import sys
from dotenv import load_dotenv
from langchain_groq import ChatGroq

# Load environment variables from the .env file in the root directory
# This allows us to access GROQ_API_KEY securely.
load_dotenv(dotenv_path="../.env")

def main():
    print("=== Simple LLM Demo ===")
    
    # Check if the API key is present
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        print("Error: GROQ_API_KEY not found in environment.")
        print("Please create a .env file based on .env.example with your key.")
        sys.exit(1)

    # Initialize the Groq model
    # We use a fast, supported model: llama3-8b-8192
    try:
        llm = ChatGroq(model="llama3-8b-8192", api_key=api_key)
    except Exception as e:
        print(f"Failed to initialize the model: {e}")
        sys.exit(1)

    print("Bot initialized successfully! Type 'exit' to quit.\n")

    # This is a simple terminal loop
    while True:
        # 1. Take user input
        user_input = input("You: ")
        
        # 2. Check for exit command
        if user_input.lower().strip() == "exit":
            print("Goodbye!")
            break
            
        # 3. Handle empty input
        if not user_input.strip():
            continue

        try:
            # 4. Send the message to the LLM
            # The invoke method sends the string directly
            response = llm.invoke(user_input)
            
            # 5. Print the LLM's answer
            # The response is an object, so we extract the .content string
            print(f"AI: {response.content}\n")
        except Exception as e:
            print(f"An error occurred during generation: {e}\n")

if __name__ == "__main__":
    main()
