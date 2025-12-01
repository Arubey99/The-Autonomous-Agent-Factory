import os
import google.generativeai as genai
from dotenv import load_dotenv
from rag_utils.retriever import retrieve_context

load_dotenv()

GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
if GOOGLE_API_KEY:
    genai.configure(api_key=GOOGLE_API_KEY)

class BaseAgent:
    def __init__(self, name, role, source_file):
        self.name = name
        self.role = role
        self.source_file = source_file
        self.model = genai.GenerativeModel('gemini-3.0-pro')

    def get_context(self, query):
        """Retrieves context specific to this agent's expertise."""
        return retrieve_context(query, source_filter=self.source_file)

    def generate_response(self, query):
        """Generates a response based on the query and retrieved context."""
        context_items = self.get_context(query)
        
        context_str = "\n\n".join([f"Context from {item['source']}:\n{item['text']}" for item in context_items])
        
        prompt = f"""
        You are {self.name}, an expert in {self.role}.
        Your knowledge is based on the following context:
        
        {context_str}
        
        User Query: {query}
        
        Answer the user's query based strictly on the provided context. If the answer is not in the context, say so.
        """
        
        try:
            response = self.model.generate_content(prompt)
            return response.text
        except Exception as e:
            return f"Error generating response: {e}"
