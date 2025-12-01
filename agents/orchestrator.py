import os
import google.generativeai as genai
from dotenv import load_dotenv
from agents.specialists import (
    IntroAgentsExpert,
    AgentQualityExpert,
    ToolsMCPExpert,
    ContextMemoryExpert,
    ProductionExpert
)

load_dotenv()

GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
if GOOGLE_API_KEY:
    genai.configure(api_key=GOOGLE_API_KEY)

class Orchestrator:
    def __init__(self):
        self.agents = {
            "IntroAgentsExpert": IntroAgentsExpert(),
            "AgentQualityExpert": AgentQualityExpert(),
            "ToolsMCPExpert": ToolsMCPExpert(),
            "ContextMemoryExpert": ContextMemoryExpert(),
            "ProductionExpert": ProductionExpert()
        }
        self.model = genai.GenerativeModel('gemini-3.0-pro')

    def route_query(self, query):
        """Decides which agent should handle the query."""
        prompt = f"""
        You are an intelligent router for a multi-agent system.
        The available agents and their expertise are:
        
        1. IntroAgentsExpert: Introduction to Agents, basic concepts.
        2. AgentQualityExpert: Ensuring agent quality, evaluation, testing.
        3. ToolsMCPExpert: Agent tools, interoperability, Model Context Protocol (MCP).
        4. ContextMemoryExpert: Context engineering, sessions, memory management.
        5. ProductionExpert: Moving from prototype to production, deployment, scaling.
        
        User Query: "{query}"
        
        Which agent is best suited to answer this query? 
        Return ONLY the name of the agent (e.g., "IntroAgentsExpert").
        If the query is general or doesn't fit a specific agent, default to "IntroAgentsExpert".
        """
        
        try:
            response = self.model.generate_content(prompt)
            agent_name = response.text.strip()
            # Basic validation
            if agent_name not in self.agents:
                return "IntroAgentsExpert"
            return agent_name
        except Exception as e:
            print(f"Routing error: {e}")
            return "IntroAgentsExpert"

    def handle_query(self, query):
        """Routes the query and returns the response."""
        agent_name = self.route_query(query)
        print(f"Routing query to: {agent_name}")
        
        agent = self.agents[agent_name]
        response = agent.generate_response(query)
        
        return {
            "agent": agent_name,
            "response": response
        }
