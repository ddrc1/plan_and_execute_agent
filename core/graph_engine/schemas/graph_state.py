from typing import Annotated, Literal, TypedDict
from operator import or_

from langgraph.graph.message import MessagesState


class TodoStatus(TypedDict):
    content: str
    status: Literal["pending", "in_progress", "completed"]


class GraphState(MessagesState):
    user_message: str
    graph_response: str
    todos: list[TodoStatus]
    files: Annotated[dict, or_]