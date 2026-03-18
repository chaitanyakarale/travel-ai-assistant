from config import llm
from state.travel_state import TravelState

def general_agent(state: TravelState):

    query = state["user_query"]
    history = state.get("history", [])

    prompt = f"""
You are a helpful travel assistant.

Conversation history:
{history}

User question:
{query}

Provide helpful travel information.
"""

    response = llm.invoke(prompt)

    return {"final_answer": response.content}
