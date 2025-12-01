import os
import sys
from agents.orchestrator import Orchestrator
from rag_utils.ingester import ingest_documents

def main():
    print("Welcome to the ADK Agent System Capstone Project!")
    
    # Check if DB exists, if not, ingest
    if not os.path.exists("chroma_db"):
        print("Initializing knowledge base...")
        ingest_documents()
    else:
        print("Knowledge base found.")

    orchestrator = Orchestrator()
    
    print("\nType 'exit' to quit, or 'ingest' to re-ingest documents.")
    
    while True:
        try:
            query = input("\nYou: ")
            if query.lower() in ['exit', 'quit']:
                break
            if query.lower() == 'ingest':
                ingest_documents()
                continue
            
            if not query.strip():
                continue
                
            result = orchestrator.handle_query(query)
            
            print(f"\n[{result['agent']}]: {result['response']}")
            
        except KeyboardInterrupt:
            break
        except Exception as e:
            print(f"An error occurred: {e}")

if __name__ == "__main__":
    main()
