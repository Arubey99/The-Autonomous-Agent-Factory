import os
import glob
import pypdf
import chromadb
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

# Configure Gemini
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
if GOOGLE_API_KEY:
    genai.configure(api_key=GOOGLE_API_KEY)

def extract_text_from_pdf(pdf_path):
    """Extracts text from a PDF file."""
    text = ""
    try:
        reader = pypdf.PdfReader(pdf_path)
        for page in reader.pages:
            text += page.extract_text() + "\n"
    except Exception as e:
        print(f"Error reading {pdf_path}: {e}")
    return text

def chunk_text(text, chunk_size=1000, overlap=200):
    """Splits text into chunks with overlap."""
    chunks = []
    start = 0
    while start < len(text):
        end = start + chunk_size
        chunks.append(text[start:end])
        start += chunk_size - overlap
    return chunks

def get_embedding(text):
    """Generates embedding using Gemini or fallback."""
    if GOOGLE_API_KEY:
        try:
            result = genai.embed_content(
                model="models/embedding-001",
                content=text,
                task_type="retrieval_document",
                title="Embedding of chunk"
            )
            return result['embedding']
        except Exception as e:
            print(f"Gemini embedding failed: {e}")
            return None
    else:
        # Fallback or error if no key. For this demo, we really need the key or a local model.
        # Returning None will cause issues.
        print("GOOGLE_API_KEY not found. Cannot generate embeddings.")
        return None

import time

def ingest_documents(rag_dir="RAG", db_path="chroma_db"):
    """Ingests PDFs from rag_dir into ChromaDB using default embeddings."""
    client = chromadb.PersistentClient(path=db_path)
    
    # Use default embedding function (all-MiniLM-L6-v2)
    collection = client.get_or_create_collection(name="agent_knowledge")

    pdf_files = glob.glob(os.path.join(rag_dir, "*.pdf"))
    
    print(f"Found {len(pdf_files)} PDF files in {rag_dir}")

    for pdf_file in pdf_files:
        print(f"Processing {pdf_file}...")
        filename = os.path.basename(pdf_file)
        text = extract_text_from_pdf(pdf_file)
        chunks = chunk_text(text)
        
        ids = []
        documents = []
        metadatas = []

        for i, chunk in enumerate(chunks):
            # No rate limiting needed for local embeddings!
            ids.append(f"{filename}_chunk_{i}")
            documents.append(chunk)
            metadatas.append({"source": filename, "chunk_id": i})
        
        if ids:
            collection.upsert(
                ids=ids,
                documents=documents,
                metadatas=metadatas
            )
            print(f"Upserted {len(ids)} chunks for {filename}")

if __name__ == "__main__":
    ingest_documents()
