from datetime import datetime

from langchain.messages import AnyMessage, HumanMessage, AIMessage
from langchain_core.runnables import Runnable
from langchain_core.prompts import ChatPromptTemplate, SystemMessagePromptTemplate
from langgraph.graph.state import Command
from langchain_google_genai import ChatGoogleGenerativeAI

from core.graph_engine.agents.validator_agent.prompt import PROMPT
from core.graph_engine.agents.validator_agent.schema import ValidatorOutput
from core.graph_engine.schemas.graph_state import GraphState, TodoStatus
from core.graph_engine.llm_models.llm import get_llm


agent: ChatGoogleGenerativeAI = get_llm()
agent_with_structured_output: Runnable = agent.with_structured_output(schema=ValidatorOutput)

def call_validator_agent(state: GraphState) -> Command:
    # messages: list[AnyMessage] = state.get("messages", [])
    user_message: str = state.get("user_message", "")
    executor_response: str = state.get("graph_response", "")
    todo_status: list[TodoStatus] = state.get("todos", [])
    current_date: str = datetime.now().strftime("%d/%m/%Y %H:%M:%S")

    prompt_template: ChatPromptTemplate = ChatPromptTemplate([
        SystemMessagePromptTemplate.from_template(template=PROMPT),
        HumanMessage(content=user_message),
        AIMessage(content=executor_response)# avaliar se é pra ta aqui ou em system message
    ])

    formated_prompt: list[AnyMessage] = prompt_template.format_messages(
        # messages=messages,
        current_date=current_date,
        todos="\n".join([step["content"] for step in todo_status])
    )

    response: ValidatorOutput = agent_with_structured_output.invoke(input=formated_prompt)
    validation_approved: bool = response.validation_approved
    
    if not validation_approved:
        additional_todo_steps: list[str] = response["additional_todo_steps"]
        for step in additional_todo_steps:
            todo_status.append(TodoStatus(content=step, status="pending"))
        
        return Command(
            goto="executor_agent",
            update={
                "todos": todo_status
            }
        )

    return Command(
        goto="update_state"
    )
