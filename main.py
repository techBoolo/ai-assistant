from dotenv import load_dotenv
import os
import sys
from typing import List, Union
from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage, BaseMessage
from langchain_core.output_parsers import StrOutputParser

def get_llm() -> ChatOllama:
    """Initialize and return the ChatOllama model with configuration from .env."""
    load_dotenv()
    model_name = os.getenv("LLM")
    
    if not model_name:
        print("Error: LLM environment variable not set in .env")
        sys.exit(1)
        
    return ChatOllama(
        model=model_name,
        temperature=0 # Ideal for technical/consistent responses
    )

def main():
    llm = get_llm()
    
    print("========================")
    print(f"Using model: {llm.model}")
    print("Type 'exit' or 'quit' to end the session.")
    print("========================\n")

    # Prompt for System Persona once at the start
    system_persona = input("System Persona (e.g., 'You are a helpful coding assistant'): ").strip()
    
    # Initialize conversation history
    # Start with system message if provided
    chat_history: List[BaseMessage] = []
    if system_persona:
        chat_history.append(SystemMessage(content=system_persona))

    # Define the prompt template with history support
    prompt = ChatPromptTemplate.from_messages([
        MessagesPlaceholder(variable_name="history"),
        ("human", "{user_input}")
    ])

    # Build the processing chain
    chain = prompt | llm | StrOutputParser()

    while True:
        try:
            # Get user input
            user_input = input("\nYou: ").strip()
            
            # Graceful termination
            if user_input.lower() in ["exit", "quit"]:
                print("Goodbye!")
                break
            
            if not user_input:
                continue

            print("AI: ", end="", flush=True)
            
            # Streaming response implementation
            full_response = ""
            for chunk in chain.stream({
                "user_input": user_input, 
                "history": chat_history
            }):
                print(chunk, end="", flush=True)
                full_response += chunk
            
            print() # Final newline after streaming

            # Update history for multi-turn dialogue
            chat_history.append(HumanMessage(content=user_input))
            chat_history.append(AIMessage(content=full_response))

        except KeyboardInterrupt:
            print("\nGoodbye!")
            break
        except Exception as e:
            print(f"\nAn error occurred: {e}")
            print("Check if Ollama is running.")

if __name__ == "__main__":
    main()
