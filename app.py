import streamlit as st
from main import ask_travel_agent

st.set_page_config(page_title="Travel AI Assistant")

st.title("✈️ Travel AI Assistant")

st.write("Ask any travel-related question.")

# store conversation history
if "messages" not in st.session_state:
    st.session_state.messages = []

# chat input
user_input = st.chat_input("Ask your travel question")

if user_input:

    # add user message
    st.session_state.messages.append(("user", user_input))

    # convert messages to history format
    history = [
        f"{role}: {msg}" for role, msg in st.session_state.messages
    ]

    # call agent with history
    response = ask_travel_agent(user_input, history)

    # store assistant response
    st.session_state.messages.append(("assistant", response))

# display chat
for role, message in st.session_state.messages:

    if role == "user":
        st.chat_message("user").write(message)
    else:
        st.chat_message("assistant").write(message)