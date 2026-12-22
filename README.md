# Q&A Chatbot

A conversational Q&A chatbot built with **Streamlit**, **LangChain**, **LangGraph**, and **Groq**.

## Features

- Interactive chat interface powered by Streamlit (`st.chat_message` / `st.chat_input`)
- Multi-turn conversation memory using LangGraph's `MemorySaver`
- Sidebar settings to customize the Groq model, temperature, and system prompt
- One-click **Clear Chat** button to start a fresh session

## Project Structure

```text
Q&AChatbot/
├── src/
│   └── husky/
│       ├── __init__.py
│       ├── app.py        # Streamlit Q&A chatbot application
│       └── app.p         # P state-machine model of the Q&A chatbot
├── .env                  # Environment variables (not committed)
├── pyproject.toml
├── requirements.txt
└── README.md
```

## Prerequisites

- Python `>=3.14`
- A [Groq API key](https://console.groq.com/)
- [`uv`](https://docs.astral.sh/uv/) (recommended) or `pip`

## Setup

1. **Install dependencies**

   Using `uv`:
   ```powershell
   uv sync
   uv add streamlit
   ```

   Or using `pip`:
   ```powershell
   pip install -r requirements.txt
   ```

2. **Configure environment variables**

   Create or update `.env` in the project root:
   ```env
   GROQ_API_KEY=your_groq_api_key_here
   GROQ_MODEL=llama-3.1-8b-instant
   ```

   `GROQ_MODEL` is optional and defaults to `llama-3.1-8b-instant`.

## Running the App

```powershell
.venv\Scripts\streamlit.exe run src\husky\app.py
```

If your virtual environment is already activated:

```powershell
streamlit run src/husky/app.py
```
