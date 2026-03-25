from langchain_mcp_adapters.client import MultiServerMCPClient
from langchain_core.tools import BaseTool

from infrastructure.mcp.connection import MCPConnection

mcp_connection = MCPConnection()
mcp_client: MultiServerMCPClient = mcp_connection.get_client

async def get_mcp_tools(tool_list: list[str]) -> list[BaseTool]:
    mcp_tools: list[BaseTool] = await mcp_client.get_tools()
    mcp_tools = [tool for tool in mcp_tools if tool.name in tool_list]

    return mcp_tools