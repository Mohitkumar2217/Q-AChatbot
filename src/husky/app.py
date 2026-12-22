import os
import uuid

import streamlit as st
from dotenv import load_dotenv
from langchain_core.messages import HumanMessage, SystemMessage
from langchain_groq import ChatGroq
from langgraph.checkpoint.memory import MemorySaver
from langgraph.graph import END, START, MessagesState, StateGraph

load_dotenv()

DEFAULT_SYSTEM_PROMPT = "You are a helpful, concise Q&A assistant."
DEFAULT_MODEL = os.getenv("GROQ_MODEL", "llama-3.1-8b-instant")


@st.cache_resource
def build_chatbot(model_name: str, temperature: float, system_prompt: str):
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        raise ValueError("GROQ_API_KEY is not set in the environment or .env file.")

    llm = ChatGroq(model=model_name, api_key=api_key, temperature=temperature)

    def chatbot_node(state: MessagesState):
        messages = [SystemMessage(content=system_prompt), *state["messages"]]
        response = llm.invoke(messages)
        return {"messages": [response]}

    graph = StateGraph(MessagesState)
    graph.add_node("chatbot", chatbot_node)
    graph.add_edge(START, "chatbot")
    graph.add_edge("chatbot", END)

    return graph.compile(checkpointer=MemorySaver())


def init_session_state():
    if "thread_id" not in st.session_state:
        st.session_state.thread_id = str(uuid.uuid4())
    if "messages" not in st.session_state:
        st.session_state.messages = []


def main():
    st.set_page_config(page_title="Q&A Chatbot", page_icon="💬", layout="centered")
    init_session_state()

    st.title("Q&A Chatbot")
    st.caption("Powered by Groq, LangChain, and LangGraph")

    with st.sidebar:
        st.header("Settings")
        model_name = st.text_input("Groq Model", value=DEFAULT_MODEL)
        temperature = st.slider("Temperature", min_value=0.0, max_value=1.0, value=0.3, step=0.1)
        system_prompt = st.text_area("System Prompt", value=DEFAULT_SYSTEM_PROMPT, height=100)

        if st.button("Clear Chat", use_container_width=True):
            st.session_state.thread_id = str(uuid.uuid4())
            st.session_state.messages = []
            st.rerun()

    if not os.getenv("GROQ_API_KEY"):
        st.error("GROQ_API_KEY is not set. Add it to your `.env` file and restart the app.")
        st.stop()

    chatbot = build_chatbot(model_name, temperature, system_prompt)
    config = {"configurable": {"thread_id": st.session_state.thread_id}}

    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    if prompt := st.chat_input("Ask a question..."):
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)

        with st.chat_message("assistant"):
            with st.spinner("Thinking..."):
                try:
                    result = chatbot.invoke(
                        {"messages": [HumanMessage(content=prompt)]},
                        config=config,
                    )
                    reply = result["messages"][-1].content
                except Exception as exc:
                    st.error(f"Error generating response: {exc}")
                    st.stop()
            st.markdown(reply)

        st.session_state.messages.append({"role": "assistant", "content": reply})


if __name__ == "__main__":
    main()
