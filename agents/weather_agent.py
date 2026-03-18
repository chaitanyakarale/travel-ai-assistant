from state.travel_state import TravelState
from config import llm
from tools.wheather_tool import get_weather

# WEATHER AGENT

def weather_agent(state: TravelState):

    query = state["user_query"]
    history = state.get("history", [])

    prompt = f"""
Conversation history:
{history}

Query:
{query}

Extract the city name from the query.
Return only the city name.
"""

    city = llm.invoke(prompt).content.strip()

    weather = get_weather(city)

    return {
        "city": city,
        "weather_data": weather
    }

