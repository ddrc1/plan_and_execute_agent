import os
from dotenv import load_dotenv

load_dotenv()

TAVILY_MCP_URL: str = os.getenv("TAVILY_MCP_URL", "")

mcp_config: dict = {
    "tavily": {
        "url": TAVILY_MCP_URL,
        "transport": "http"
    }
}