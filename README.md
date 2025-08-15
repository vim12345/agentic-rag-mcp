# MCP-powered Agentic RAG (local)

## Overview
This sample project demonstrates a minimal local setup for an agentic RAG system using:
- Ollama LLM (local) as the model server
- MCP (Model Context Protocol) to connect LLM and tools
- ChromaDB as local vector store (sample)

## Structure
- main.py: MCP agent server starter
- mcp_config.yaml: example config
- tools/chromadb_tool.py: ChromaDB vector search tool for MCP
- rag_agent.py: simple client wrapper to query the MCP agent
- data/sample_docs: example docs to ingest into Chroma

## Quick start
1. Create virtualenv and install requirements:
   python -m venv .venv
   source .venv/bin/activate
   pip install -r requirements.txt
2. Start Ollama (or other LLM server) and pull a model:
   ollama serve
   ollama pull mistral
3. (Optional) Load docs into Chroma (see below or use a script)
4. Run the MCP agent:
   python main.py
5. Ask the agent from another terminal:
   python -c "from rag_agent import get_rag_response; print(get_rag_response(\"What is MCP?\"))"

## Notes
- This is a minimal starter. You will likely want to:
  - Add persistence/config for Chroma (persistence directory)
  - Implement robust tool interfaces following your MCP server routes
  - Add a frontend (Streamlit) or CLI wrapper
