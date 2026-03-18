from config import *
from agents.general_agent import general_agent
from agents.weather_agent import weather_agent
from agents.response_agent import response_agent
from agents.orchestrator_agent import orchestrator_agent, router
# from router import router
from langgraph.checkpoint.memory import MemorySaver
from state.travel_state import TravelState


# BUILD GRAPH

builder = StateGraph(TravelState)

builder.add_node("orchestrator_agent", orchestrator_agent)
builder.add_node("weather_agent", weather_agent)
builder.add_node("general_agent", general_agent)
builder.add_node("response_agent", response_agent)

builder.set_entry_point("orchestrator_agent")

builder.add_conditional_edges(
    "orchestrator_agent",
    router,
    {
        "weather_agent": "weather_agent",
        "general_agent": "general_agent"
    }
)

builder.add_edge("weather_agent", "response_agent")
builder.add_edge("general_agent", END)
builder.add_edge("response_agent", END)

# MEMORY

memory = MemorySaver()

graph = builder.compile(checkpointer=memory)