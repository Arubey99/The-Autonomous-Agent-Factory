"""
ADK-compatible agent for the Capstone Project.
This agent integrates the RAG-powered Q&A system and the agent generator.
"""

import sys
import os

# Add parent directory to path to import our modules
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from google.adk import Agent
from google.adk.models import Gemini
from agents.orchestrator import Orchestrator
from agents.meta_agent import MetaAgent
from rag_utils.ingester import ingest_documents

# Initialize RAG if needed
if not os.path.exists("chroma_db"):
    print("Initializing knowledge base...")
    ingest_documents()

# Initialize agents
orchestrator = Orchestrator()
meta_agent = MetaAgent()

def answer_question(query: str) -> str:
    """
    Answers questions using specialized RAG-powered agents.
    
    Args:
        query: The question to answer about AI agents, tools, MCP, quality, etc.
        
    Returns:
        str: The answer from the appropriate specialist agent.
    """
    result = orchestrator.handle_query(query)
    return f"[{result['agent']}]: {result['response']}"

def create_agent(description: str) -> str:
    """
    Generates a new Python agent based on the provided description.
    
    Args:
        description: Description of the agent you want to create.
        
    Returns:
        str: Success message with the generated code and file path.
    """
    result = meta_agent.create_agent(description)
    
    if result['success']:
        return f"✅ Agent created successfully!\n\nFile: {result['filename']}\nPath: {result['filepath']}\n\nCode:\n```python\n{result['code']}\n```"
    else:
        return f"❌ Error creating agent: {result.get('error', 'Unknown error')}"

# Define the root agent
root_agent = Agent(
    model=Gemini(model="gemini-3.0-pro"),
    name="adk_agent_system",
    description="Multi-agent system with RAG for Q&A and dynamic agent generation",
    instruction="""You are part of a multi-agent system for the AI Agents Intensive Capstone Project.

You have access to two main capabilities:

1. **answer_question**: Ask questions about AI agents, tools, MCP, agent quality, context/memory, or production deployment.
   The system will route your query to the appropriate specialist agent.
   
2. **create_agent**: Describe an agent you want to create, and the system will generate Python code for it
   and save it to the agents/generated/ directory.

Examples:
- "What is the Model Context Protocol?" → Use answer_question
- "How do I ensure agent quality?" → Use answer_question
- "Create an agent that helps with Python debugging" → Use create_agent
- "I need an agent for code review" → Use create_agent

When a user asks a question, use the appropriate tool. Be helpful and conversational.""",
    tools=[answer_question, create_agent]
)
