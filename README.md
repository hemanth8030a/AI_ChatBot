# 🤖 Open-Source AI Chatbot

A lightweight, real-time conversational AI web application built with **Python**, **Streamlit**, and the **Groq API**. It dynamically fetches available open-source LLMs from your Groq account, streams responses token-by-token, and maintains multi-turn conversation memory across sessions.

## ✨ Features
- **Real-Time Token Streaming:** Uses Python generators and `st.write_stream` for low-latency, live text rendering.
- **Dynamic Model Discovery:** Automatically queries the Groq `/models` endpoint at startup to populate active text-generation models without hardcoded model IDs.
- **Persistent Session Memory:** Preserves multi-turn chat history using `st.session_state` with a one-click reset option.
- **Secure Configuration:** Loads API credentials cleanly from environment variables via `python-dotenv`.

## 🛠️ Tech Stack
- **Language:** Python 3.10+
- **Frontend UI:** Streamlit
- **LLM Inference:** Groq Python SDK
- **Environment Management:** `python-dotenv`

## 🚀 Getting Started

### 1. Clone the Repository

git clone [https://github.com/your-username/your-repo-name.git](https://github.com/your-username/your-repo-name.git)
cd your-repo-name

2. Install Dependencies
Bash
pip install -r requirements.txt

3. Configure Environment Variables
Create a .env file in the root directory and add your Groq API key (get a free key at console.groq.com):

Code snippet
GROQ_API_KEY=gsk_your_api_key_here


4. Run the Application
Bash
streamlit run agent.py


📂 Project Structure
Plaintext
├── agent.py              # Main Streamlit application and streaming chat loop
├── requirements.txt    # Python package dependencies
└── .env                # Environment variables (excluded from Git)
