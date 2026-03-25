from datetime import datetime

from langchain.agents import create_agent
from langchain.messages import AnyMessage, HumanMessage, AIMessage
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder, SystemMessagePromptTemplate
from langchain_core.tools import BaseTool
from langgraph.graph.state import CompiledStateGraph

from core.services.mcp_service import get_mcp_tools_service
from core.graph_engine.schemas.graph_state import GraphState, TodoStatus
from core.graph_engine.llm_models.llm import get_llm
from core.graph_engine.agents.executor_agent.prompt import PROMPT
from core.graph_engine.agents.executor_agent.schema import CustomAgentState
from core.graph_engine.tools.todo import write_todos, read_todos
from core.graph_engine.tools.file_system import ls, read_file, write_file

agent: CompiledStateGraph | None = None



async def call_executor_agent(state: GraphState) -> GraphState:
    global agent

    if not agent:
        mcp_tools: list[BaseTool] = await get_mcp_tools_service(tool_list=["tavily_search"])

        agent = create_agent(
            name="agent_executor",
            model=get_llm(),
            state_schema=CustomAgentState,
            tools=[ls, read_file, write_file, write_todos, read_todos] + mcp_tools
        )

    messages: list[AnyMessage] = state.get("messages", [])
    todos: list[TodoStatus] = state.get("todos", [])
    files: dict = state.get("files", {})
    user_message: str = state.get("user_message", "")
    current_date: str = datetime.now().strftime("%d/%m/%Y %H:%M:%S")

    prompt_template: ChatPromptTemplate = ChatPromptTemplate([
        SystemMessagePromptTemplate.from_template(template=PROMPT),
        MessagesPlaceholder(variable_name="messages"),
        HumanMessage(content=user_message)
    ])

    formated_prompt: list[AnyMessage] = prompt_template.format_messages(
        messages=messages,
        current_date=current_date
    )

    response: CustomAgentState = await agent.ainvoke(input={"messages": formated_prompt, "todos": todos, "files": files})
    message: AIMessage = response["messages"][-1]

    graph_response: str
    if type(message.content) == list:
        graph_response = " ".join([content["text"] for content in message.content if content["type"] == "text"])
    else:
        graph_response = message.content

    todos = response["todos"]
    files = response["files"]

    return {"graph_response": graph_response, "todos": todos, "files": files}