from langchain.messages import HumanMessage, AIMessage

from core.graph_engine.schemas.graph_state import GraphState

def update_state(state: GraphState) -> GraphState:
    user_message: str = state.get("user_message", "")
    graph_response: str = state.get("graph_response", "")

    return {"messages": [
        HumanMessage(content=user_message),
        AIMessage(content=graph_response)
    ]}