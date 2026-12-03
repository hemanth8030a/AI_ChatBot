import os
import streamlit as st
from dotenv import load_dotenv
from groq import Groq

# 1. Load environment variables
load_dotenv()

st.set_page_config(page_title="AI Chatbot", page_icon="🤖")
st.title("🤖 Open-Source AI Chatbot")

# 2. Validate API Key
api_key = os.getenv("GROQ_API_KEY")
if not api_key:
    st.error("GROQ_API_KEY not found. Add it to your .env file.")
    st.stop()

client = Groq(api_key=api_key)

# 3. Sidebar controls
with st.sidebar:
    st.header("Settings")
    model_choice = st.selectbox(
        "Model",
        options=[
            "meta-llama/llama-4-scout-17b-16e-instruct",
            "openai/gpt-oss-20b",
        ],
        index=0,
    )
    if st.button("Clear Chat"):
        st.session_state.messages = [
            {"role": "system", "content": "You are a helpful, concise AI assistant."}
        ]
        st.rerun()

# 4. Initialize chat history in session_state
if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "system", "content": "You are a helpful, concise AI assistant."}
    ]

# 5. Render existing chat messages (skip the hidden system prompt)
for msg in st.session_state.messages:
    if msg["role"] != "system":
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])

# 6. Helper generator to yield text chunks from Groq's stream
def stream_response(messages, model):
    stream = client.chat.completions.create(
        model=model,
        messages=messages,
        stream=True,
    )
    for chunk in stream:
        content = chunk.choices[0].delta.content
        if content:
            yield content

# 7. Handle new user input
if prompt := st.chat_input("Ask me anything..."):
    # Append and display user message
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # Stream and save assistant response
    with st.chat_message("assistant"):
        try:
            full_response = st.write_stream(
                stream_response(st.session_state.messages, model_choice)
            )
            st.session_state.messages.append(
                {"role": "assistant", "content": full_response}
            )
        except Exception as e:
            st.error(f"API Error: {e}")