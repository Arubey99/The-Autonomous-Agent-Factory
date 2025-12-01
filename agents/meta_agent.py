import os
import google.generativeai as genai
from dotenv import load_dotenv
import re

load_dotenv()

GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
if GOOGLE_API_KEY:
    genai.configure(api_key=GOOGLE_API_KEY)

class MetaAgent:
    """Agent that generates new agent code based on user descriptions."""
    
    def __init__(self):
        self.model = genai.GenerativeModel('gemini-3.0-pro')
        self.generated_dir = "agents/generated"
        os.makedirs(self.generated_dir, exist_ok=True)
    
    def generate_agent(self, description):
        """Generates agent code based on description and RAG context."""
        
        # Retrieve ADK specific context to help write better code
        from rag_utils.retriever import retrieve_context
        
        # Search for ADK code examples and patterns
        adk_context = retrieve_context("Google ADK python agent code example definition tools", n_results=3)
        context_str = "\n\n".join([f"Reference Code/Docs:\n{item['text']}" for item in adk_context])
        
        prompt = f"""
        You are an expert Python developer specializing in creating AI agents using the Google Agent Development Kit (ADK).
        
        Your task is to create a Python agent class based on the user's description, using the provided ADK documentation/examples as a reference.
        
        User Description: "{description}"
        
        Reference Material (ADK Docs/Examples):
        {context_str}
        
        Requirements:
        1. The agent should inherit from BaseAgent (from agents.base_agent)
        2. Include a unique name and role
        3. Specify a source_file (can be None if not using RAG)
        4. Override generate_response() if custom logic is needed
        5. Add helpful docstrings
        
        Return ONLY the Python code, no explanations. Use this format:
        
        ```python
        from agents.base_agent import BaseAgent
        
        class YourAgentName(BaseAgent):
            def __init__(self):
                super().__init__(
                    name="AgentName",
                    role="Agent Role",
                    source_file=None  # or "filename.pdf"
                )
            
            # Add custom methods as needed
        ```
        
        Make sure the class name is descriptive and follows PascalCase naming.
        """
        
        try:
            response = self.model.generate_content(prompt)
            code = response.text
            
            # Extract code from markdown if present
            if "```python" in code:
                code = code.split("```python")[1].split("```")[0].strip()
            elif "```" in code:
                code = code.split("```")[1].split("```")[0].strip()
            
            return code
        except Exception as e:
            return f"Error generating agent: {e}"
    
    def save_agent(self, code, filename=None):
        """Saves generated agent code to a file."""
        try:
            # Extract class name from code
            class_match = re.search(r'class\s+(\w+)\s*\(', code)
            if class_match:
                class_name = class_match.group(1)
                if not filename:
                    filename = f"{class_name.lower()}.py"
            else:
                if not filename:
                    filename = "generated_agent.py"
            
            filepath = os.path.join(self.generated_dir, filename)
            
            with open(filepath, 'w') as f:
                f.write(code)
            
            return {
                "success": True,
                "filepath": filepath,
                "filename": filename
            }
        except Exception as e:
            return {
                "success": False,
                "error": str(e)
            }
    
    def create_agent(self, description):
        """Creates and saves a new agent based on description."""
        code = self.generate_agent(description)
        
        if code.startswith("Error"):
            return {
                "success": False,
                "error": code
            }
        
        result = self.save_agent(code)
        result["code"] = code
        return result
