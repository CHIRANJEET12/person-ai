import streamlit as st
import requests
import time


API_URL = "http://127.0.0.1:8000/chat"

if "messages" not in st.session_state:
    st.session_state.messages = []

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []


for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

prompt = st.chat_input("What is up?")


if prompt:
    st.session_state.chat_history.append(prompt)

    with st.chat_message("user"):
        st.markdown(prompt)

    st.session_state.messages.append({
        "role": "user",
        "content": prompt
    })

    response = requests.post(
        API_URL,
        json={"message": prompt}
    )

    ai_response = response.json()["response"]

    with st.chat_message("assistant"):
        st.markdown(ai_response)

    st.session_state.messages.append({
        "role": "assistant",
        "content": ai_response
    })
    
with st.sidebar:
    st.write("Chiranjeet Dwivedy")
    st.write("### Chat History")

    if st.session_state.chat_history:
        selected_prompt = st.radio(
            "Previous Prompts",
            st.session_state.chat_history
        )