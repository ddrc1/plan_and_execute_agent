from datetime import datetime

from langchain.messages import AnyMessage, HumanMessage
from langchain_core.runnables import Runnable
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder, SystemMessagePromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI

from core.graph_engine.agents.planner_agent.schema import TodoListOutput
from core.graph_engine.schemas.graph_state import GraphState, TodoStatus
from core.graph_engine.agents.planner_agent.prompt import PROMPT
from core.graph_engine.llm_models.llm import get_llm


agent: ChatGoogleGenerativeAI = get_llm()
agent_with_structured_output: Runnable = agent.with_structured_output(schema=TodoListOutput)


def call_planner_agent(state: GraphState) -> GraphState:
    messages: list[AnyMessage] = state.get("messages", [])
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

    response: TodoListOutput = agent_with_structured_output.invoke(input=formated_prompt)
    todo_steps: list[str] = response.steps

    todo_status_list: list[TodoStatus] = []
    for step in todo_steps:
        todo_status_list.append(TodoStatus(content=step, status="pending"))

    return {"todos": todo_status_list}
