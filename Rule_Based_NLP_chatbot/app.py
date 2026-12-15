import streamlit as st
from nltk.chat.util import Chat
from chatbot_project import pairs, reflections

st.set_page_config(page_title="Rule-Based Chatbot", page_icon="🤖")
st.title("🤖 NLTK Rule-Based Chatbot")
st.caption("Type a message below to start a conversation. Type 'quit' to end.")

if "chatbot" not in st.session_state:
    st.session_state.chatbot = Chat(pairs, reflections)

if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "assistant", "content": "Hi, I'm thecleverprogrammer and I like to chat!"}
    ]

with st.sidebar:
    if st.button("Clear Chat"):
        st.session_state.messages = [
            {"role": "assistant", "content": "Hi, I'm thecleverprogrammer and I like to chat!"}
        ]
        st.rerun()

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if prompt := st.chat_input("Type your message here..."):
    st.chat_message("user").markdown(prompt)
    st.session_state.messages.append({"role": "user", "content": prompt})

    response = st.session_state.chatbot.respond(prompt.lower())
    with st.chat_message("assistant"):
        st.markdown(response)
    st.session_state.messages.append({"role": "assistant", "content": response})