from langgraph.types import Command
from langchain.tools import tool, ToolRuntime
from langchain.messages import ToolMessage

from core.graph_engine.tools.descriptions.file_system_description import LS_DESCRIPTION, READ_FILE_DESCRIPTION, WRITE_FILE_DESCRIPTION

@tool(description=LS_DESCRIPTION)
def ls(tool_runtime: ToolRuntime) -> list[str]:
    """
    List all files in the virtual filesystem.
    """
    state: dict = tool_runtime.state
    files: dict = state.get("files", {})
    
    return list(files.keys())

@tool(description=READ_FILE_DESCRIPTION)
def read_file(tool_runtime: ToolRuntime, file_path: str, offset: int = 0, limit: int = 2000) -> str:
    """
    Read file content from virtual filesystem with optional offset and limit

    Args:
        file_path: Path to the file to read
        tool_runtime: Runtime context
        offset: Line number to start reading from (default: 0)
        limit: Maximum number of lines to read (default: 2000)

    Returns:
        Formatted file content with line numbers, or error message if file not found
    """
    state: dict = tool_runtime.state
    files: dict = state.get("files", {})
    if file_path not in files:
        return f"Error: File '{file_path}' not found"
    
    content: str = files[file_path]
    if not content:
        return "System reminder: File exists but has empty contents"
    
    lines: list[str] = content.splitlines()
    start_index: int = offset
    end_index: int = min(start_index + limit, len(lines))

    if start_index >= len(lines):
        return f"Error: Line offset {offset} extends file length ({len(lines)} lines)"

    result_lines = []
    for i in range(start_index, end_index):
        line_content: str = lines[i][:2000] #truncate long lines
        result_lines.append(f"{i + 1:6d}\t{line_content}")

    return "\n".join(result_lines)

@tool(description=WRITE_FILE_DESCRIPTION)
def write_file(tool_runtime: ToolRuntime, file_path: str, content: str) -> Command:
    """
    Write content to a file in the virtual filesystem

    Args:
        tool_runtime: Runtime context
        file_path: Path where the file should be created/updated
        content: Content to write the file

    Returns
        Command to update agent state with new file content
    """
    state: dict = tool_runtime.state
    tool_call_id: str = tool_runtime.tool_call_id
    files: dict = state.get("files", {})
    files[file_path] = content

    return Command(update={
        "files": files,
        "messages": [
            ToolMessage(f"Updated file {file_path}", tool_call_id=tool_call_id)
        ]
    })
