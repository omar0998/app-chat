import streamlit as st
import os
from main import query

col1, col2, col3 = st.columns([1, 1, 1])
with col2:
    st.image("logo.png", use_container_width=False, width=150)
st.divider()
chat_placeholder = st.empty()


with st.sidebar:
    st.image("logo.png", use_container_width=True)
    st.markdown("### 🍴 Golden Taste Restaurant")
    st.markdown("**Address:** 123 Main Street, San Diego, Carabobo")
    st.markdown("**Open Hours:** 10:00 AM - 11:00 PM")
    st.markdown("**Contact:** +58 123 456 789")
    st.divider()
    st.markdown("💬 _Your AI-powered assistant for delicious answers!_")


def init_chat_history():
    """Initialize chat history with a welcome message."""
    if "messages" not in st.session_state:
        st.session_state["messages"] = [
            {
                "role": "assistant",
                "content": "Hello! Welcome to Golden Taste Restaurant! 🍽️ I'm happy to help you with any questions or concerns you may have. What can I assist you with today?"
            }
        ]   

def start_chat():
    """Start the chatbot conversation."""
   
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    if prompt := st.chat_input("Ask me anything about Golden Taste..."):
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)

        response = query(prompt)
        answer = response.get("answer") if isinstance(response, dict) else str(response)

        st.session_state.messages.append({"role": "assistant", "content": answer})
        with st.chat_message("assistant"):
            st.markdown(answer)

if __name__ == "__main__":
    init_chat_history()
    start_chat()