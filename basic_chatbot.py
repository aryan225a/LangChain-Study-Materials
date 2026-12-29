from langchain.chat_models import init_chat_model
from langchain_core.messages import SystemMessage, HumanMessage
from dotenv import load_dotenv
import os
import streamlit as st

load_dotenv()

st.set_page_config(
    page_title="ChatBot",
    page_icon="🤖"
)

st.title("🤖 ChatBot")

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

model = init_chat_model("google_genai:gemini-3.7-flash",temperature=0.5,max_tokens=1024,api_key=GEMINI_API_KEY)

if "chat_history" not in st.session_state:
    st.session_state.chat_history = [
        SystemMessage(content="You are a helpful assistant")
    ]

query_input = st.text_input("Enter your query:")

if st.button("Send") and query_input:

    st.session_state.chat_history.append(HumanMessage(content=query_input))

    result = model.invoke(st.session_state.chat_history)

    st.markdown(result.text)

    st.session_state.chat_history.append(result)