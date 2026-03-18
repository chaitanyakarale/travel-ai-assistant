# import os
# import requests
# from typing import TypedDict, Optional, List
# from state.travel_state import TravelState
# from graph import builder, graph
# from dotenv import load_dotenv
# from langchain_groq import ChatGroq
# from langgraph.graph import StateGraph, END
# from langgraph.checkpoint.memory import MemorySaver

from graph import graph

# AGENT INTERFACE

def ask_travel_agent(query, history=None):

    if history is None:
        history = []

    config = {"configurable": {"thread_id": "travel_session"}}

    result = graph.invoke(
        {
            "user_query": query,
            "history": history
        },
        config=config
    )

    return result["final_answer"]


# def run():

#     print("Travel AI Assistant")
#     print("Type 'exit' to quit")

#     history = []

#     while True:

#         query = input("\nAsk your travel question: ")

#         if query.lower() == "exit":
#             break

#         history.append(f"user: {query}")

#         answer = ask_travel_agent(query, history)

#         history.append(f"assistant: {answer}")

#         print("\nAI Response:\n")
#         print(answer)


# if __name__ == "__main__":
#     run()