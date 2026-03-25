from langgraph.graph.state import CompiledStateGraph, StateGraph, START, END

from core.graph_engine.schemas.graph_state import GraphState
from core.graph_engine.agents.planner_agent.agent import call_planner_agent
from core.graph_engine.agents.executor_agent.agent import call_executor_agent
from core.graph_engine.agents.validator_agent.agent import call_validator_agent
from core.graph_engine.regular_nodes.update_state_node import update_state


graph: StateGraph = StateGraph(state_schema=GraphState)

graph.add_node(node="planner_agent", action=call_planner_agent)
graph.add_node(node="executor_agent", action=call_executor_agent)
graph.add_node(node="validator_agent", action=call_validator_agent)
graph.add_node(node="update_state", action=update_state)

graph.add_edge(start_key=START, end_key="planner_agent")
graph.add_edge(start_key="planner_agent", end_key="executor_agent")
graph.add_edge(start_key="executor_agent", end_key="validator_agent")
graph.add_edge(start_key="update_state", end_key=END)

compiled_graph: CompiledStateGraph = graph.compile()
