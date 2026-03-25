from langchain_core.tools import BaseTool

from infrastructure.mcp.repository import get_mcp_tools

async def get_mcp_tools_service(tool_list: list[str]) -> list[BaseTool]:
    return await get_mcp_tools(tool_list)