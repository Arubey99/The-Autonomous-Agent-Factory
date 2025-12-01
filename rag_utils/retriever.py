import os
import chromadb
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
if GOOGLE_API_KEY:
    genai.configure(api_key=GOOGLE_API_KEY)

def get_query_embedding(text):
    """Generates embedding for query using Gemini."""
    if GOOGLE_API_KEY:
        try:
            result = genai.embed_content(
                model="models/embedding-001",
                content=text,
                task_type="retrieval_query"
            )
            return result['embedding']
        except Exception as e:
            print(f"Gemini embedding failed: {e}")
            return None
    return None

def retrieve_context(query, db_path="chroma_db", n_results=3, source_filter=None):
    """Retrieves relevant context from ChromaDB using default embeddings."""
    client = chromadb.PersistentClient(path=db_path)
    collection = client.get_collection(name="agent_knowledge")
    
    where_filter = None
    if source_filter:
        where_filter = {"source": source_filter}

    results = collection.query(
        query_texts=[query], # Pass text directly, Chroma handles embedding
        n_results=n_results,
        where=where_filter
    )
    
    # Flatten results
    contexts = []
    if results['documents']:
        for i, doc in enumerate(results['documents'][0]):
            meta = results['metadatas'][0][i]
            contexts.append({
                "text": doc,
                "source": meta['source']
            })
    
    return contexts
