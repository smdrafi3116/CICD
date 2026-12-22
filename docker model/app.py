
import streamlit as st
from openai import OpenAI

# Page configuration
st.set_page_config(
    page_title="Local Llama Chatbot",
    page_icon="🤖",
    layout="centered"
)

# Connect to Docker Model Runner
client = OpenAI(
    base_url="http://localhost:12434/engines/v1",
    api_key="docker"
)

MODEL = "ai/llama3.2:1B-Q4_0"

# Frontend title
st.title(" Llama Chatbot Using Docker Model")
st.caption("Powered by Docker Model Runner")

# System instruction
system_prompt = st.text_area(
    "System Role",
    value="You are a helpful AI assistant. Explain concepts in simple English with examples."
)

# Store conversation
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display previous messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

# User input
user_input = st.chat_input("Ask anything...")

if user_input:
    # Display user message
    st.session_state.messages.append({
        "role": "user",
        "content": user_input
    })

    with st.chat_message("user"):
        st.write(user_input)

    # Prepare conversation
    messages = [
        {"role": "system", "content": system_prompt}
    ] + st.session_state.messages

    # Generate response
    with st.chat_message("assistant"):
        with st.spinner("Llama is thinking..."):
            try:
                response = client.chat.completions.create(
                    model=MODEL,
                    messages=messages,
                    temperature=0.7
                )

                answer = response.choices[0].message.content
                st.write(answer)

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer
                })

            except Exception as e:
                st.error(f"Error: {e}")

# Clear chat
if st.button("Clear Chat"):
    st.session_state.messages = []
    st.rerun()
