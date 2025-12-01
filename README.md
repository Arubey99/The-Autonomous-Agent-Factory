# ADK Agent System - Capstone Project

A multi-agent system built with the Agent Development Kit (ADK) for the AI Agents Intensive Course. This system uses RAG (Retrieval-Augmented Generation) to answer questions based on course PDFs and can generate new agents on-demand.

## Quick Start

1. **Install dependencies**:
```bash
pip install -r requirements.txt
```

2. **Set your API key** in `.env`:
```
GOOGLE_API_KEY=your_api_key_here
```

3. **Run with ADK** (Recommended):
```bash
adk web
```
Open `http://localhost:8000` and select `adk_agent`

## Features

- 🤖 **Multi-Agent System**: 5 specialized agents + orchestrator + meta-agent
- 📚 **RAG-Powered Q&A**: Answers from course PDF knowledge base
- ⚡ **Agent Generator**: Create new agents via natural language
- 🌐 **Multiple Interfaces**: ADK web UI, custom Flask UI, or CLI

## Project Structure

```
ccapstone/
├── adk_agent/              # ADK-compatible agent
│   ├── agent.py            # Main agent definition
│   └── __init__.py
├── agents/
│   ├── base_agent.py       # Base agent class
│   ├── specialists.py      # 5 specialized agents
│   ├── orchestrator.py     # Query router
│   ├── meta_agent.py       # Agent generator
│   └── generated/          # Auto-generated agents
├── rag_utils/
│   ├── ingester.py         # PDF processing
│   └── retriever.py        # Context retrieval
├── RAG/                    # Course PDFs
├── app.py                  # Flask web (alternative)
└── main.py                 # CLI interface
```

## Usage

### ADK Web Interface (Recommended)

```bash
adk web
```

Interface: `http://localhost:8000`

**Ask Questions**:
- "What is the Model Context Protocol?"
- "How do I ensure agent quality?"

**Generate Agents**:
- "Create an agent that helps with Python debugging"
- "I need an agent for code review"

### Alternative Interfaces

**Custom Flask UI**:
```bash
python app.py
# Visit http://localhost:5000
```

**CLI**:
```bash
python main.py
```

## Specialized Agents

1. **IntroAgentsExpert** - Introduction to Agents
2. **AgentQualityExpert** - Quality & Evaluation
3. **ToolsMCPExpert** - Tools & MCP
4. **ContextMemoryExpert** - Context & Memory
5. **ProductionExpert** - Production Deployment

## Capstone Requirements

✅ Multi-agent system (orchestrator + specialists + meta-agent)  
✅ RAG with ChromaDB  
✅ Custom tools (PDF ingestion, agent generation)  
✅ Gemini API integration  
✅ Sessions & state management  
✅ Deployment ready (Flask + ADK compatible)

## Technologies

- Google Gemini API
- ChromaDB (vector database)
- ADK (Agent Development Kit)
- Flask
- pypdf

---

Built for the AI Agents Intensive - Capstone Project
