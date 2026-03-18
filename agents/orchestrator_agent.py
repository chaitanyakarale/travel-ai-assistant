from state.travel_state import TravelState
from config import llm 

# ORCHESTRATOR AGENT

def orchestrator_agent(state: TravelState):

    query = state["user_query"]
    history = state.get("history", [])

    prompt = f"""
You are an orchestrator agent for a travel assistant.

Conversation history:
{history}

User query:
{query}

Decide which agent should handle this query.

Options:
WEATHER → if the question needs weather or clothing advice
GENERAL → for all other travel questions

Respond with only one word: WEATHER or GENERAL
"""

    decision = llm.invoke(prompt).content.strip()

    if "WEATHER" in decision:
        return {"route": "weather_agent"}

    return {"route": "general_agent"}
# ROUTER
def router(state: TravelState):

    return state["route"]