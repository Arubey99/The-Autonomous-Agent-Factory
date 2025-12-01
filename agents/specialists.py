from agents.base_agent import BaseAgent

class IntroAgentsExpert(BaseAgent):
    def __init__(self):
        super().__init__(
            name="IntroAgentsExpert",
            role="Introduction to Agents",
            source_file="Introduction to Agents.pdf"
        )

class AgentQualityExpert(BaseAgent):
    def __init__(self):
        super().__init__(
            name="AgentQualityExpert",
            role="Agent Quality",
            source_file="Agent Quality.pdf"
        )

class ToolsMCPExpert(BaseAgent):
    def __init__(self):
        super().__init__(
            name="ToolsMCPExpert",
            role="Tools & MCP",
            source_file="Agent Tools & Interoperability with Model Context Protocol (MCP).pdf"
        )

class ContextMemoryExpert(BaseAgent):
    def __init__(self):
        super().__init__(
            name="ContextMemoryExpert",
            role="Context & Memory",
            source_file="Context Engineering_ Sessions & Memory.pdf"
        )

class ProductionExpert(BaseAgent):
    def __init__(self):
        super().__init__(
            name="ProductionExpert",
            role="Prototype to Production",
            source_file="Prototype to Production.pdf"
        )
