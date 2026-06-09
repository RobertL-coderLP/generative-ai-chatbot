
import streamlit as st
from openai import OpenAI

st.set_page_config(
    page_title="Generative AI Chatbot",
    page_icon="🤖",
    layout="centered"
)

st.markdown(
    """
    <h1 style='
        text-align: center;
        color: white;
        background-color: black;
        padding: 20px;
        border-radius: 10px;
    '>
        🤖 Generative AI Chatbot
    </h1>
    """,
    unsafe_allow_html=True
)

st.caption("Uses chat history if available. Otherwise starts with a blank chat.")
st.caption("Remember notes.")

client = OpenAI(api_key=st.secrets["OPENAI_API_KEY"])

if "messages" not in st.session_state:
    st.session_state.messages = [
        {
            "role": "system",
            "content": (
                "You are a helpful generative AI chatbot. "
                "Use chat history if available, otherwise start with a blank chat. "
                "Remember notes from the conversation."
            )
        }
    ]

for message in st.session_state.messages:
    if message["role"] != "system":
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

user_input = st.chat_input("Ask something...")

if user_input:
    st.session_state.messages.append(
        {"role": "user", "content": user_input}
    )

    with st.chat_message("user"):
        st.markdown(user_input)

    response = client.chat.completions.create(
        model="gpt-5-mini",
        messages=st.session_state.messages
    )

    answer = response.choices[0].message.content

    st.session_state.messages.append(
        {"role": "assistant", "content": answer}
    )

    with st.chat_message("assistant"):
        st.markdown(answer)
