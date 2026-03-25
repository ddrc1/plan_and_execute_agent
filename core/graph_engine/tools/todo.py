from langgraph.types import Command
from langchain.tools import tool, ToolRuntime
from langchain.messages import ToolMessage

from core.graph_engine.schemas.graph_state import TodoStatus, GraphState
from core.graph_engine.tools.descriptions.todo_description import UPDATE_TODOS_DESCRIPTION


@tool(description=UPDATE_TODOS_DESCRIPTION)
def write_todos(tool_runtime: ToolRuntime, todos: list[TodoStatus]) -> Command:
    """Update the todo list for task planning and tracking

    Args:
        tool_runtime: Runtime context
        todos: Todo list items with content and status

    Returns:
        Command to update agent state with new todo list
    """
    tool_call_id: str = tool_runtime.tool_call_id

    return Command(
        update={
            "todos": todos,
            "messages": [
                ToolMessage(content=f"Updated todo list {todos}", tool_call_id=tool_call_id)
            ]
        }
    )

@tool(parse_docstring=True)
def read_todos(tool_runtime: ToolRuntime) -> str:
    """Read the current todo list from the agent state.
    This tool allows the agent to retrieve and review the current todo list to stay focused on remaining tasks and track progress through complex workflows.

    Args:
        tool_runtime: Runtime context

    Returns:
        Formatted string representation of the current todo list
    """
    state: GraphState = tool_runtime.state
    todos: list[TodoStatus] = state.get("todos", [])
    
    if not todos:
        return "No todos currently in the list"
    
    result: str = "Current TODO List:\n"
    for i, todo in enumerate(todos, 1):
        result += f"{i}. {todo['content']} ({todo['status']})\n"

    return result.strip()