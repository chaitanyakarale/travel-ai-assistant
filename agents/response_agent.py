# RESPONSE AGENT
from state.travel_state import TravelState
from config import llm

def response_agent(state: TravelState):

    query = state["user_query"]
    weather = state.get("weather_data")
    city = state.get("city")
    history = state.get("history", [])

    prompt = f"""
Conversation history:
{history}

User question:
{query}

City:
{city}

Weather information:
{weather}

Provide helpful travel advice including clothing suggestions.
"""

    response = llm.invoke(prompt)

    return {"final_answer": response.content}

