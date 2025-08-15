import requests
import json

MCP_SERVER_URL = "http://localhost:5000"

def get_rag_response(query: str) -> str:
    """Send a query to the local MCP agent and return the agent's response.

    This function assumes the MCP server exposes an /ask endpoint that accepts
    JSON payload: {"query": <str>}
    and returns JSON: {"response": <str>}
    If your MCP server uses a different API, adjust accordingly.
    """
    try:
        resp = requests.post(f"{MCP_SERVER_URL}/ask", json={"query": query}, timeout=20)
        resp.raise_for_status()
        data = resp.json()
        return data.get("response") or data.get("answer") or json.dumps(data)
    except Exception as e:
        return f"Error contacting MCP server: {e}"
