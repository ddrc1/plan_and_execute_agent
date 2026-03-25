from typing import Annotated
from operator import or_

from langchain.agents import AgentState

from core.graph_engine.schemas.graph_state import TodoStatus


class CustomAgentState(AgentState):
    todos: list[TodoStatus]
    files: Annotated[dict, or_]