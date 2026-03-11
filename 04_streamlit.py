import streamlit as st
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()
client = OpenAI()

with st.sidebar:
    st.title("ChatBot")

if "messages" not in st.session_state:
    st.session_state['messages'] = [{"role":"system","content":"you are a helpful assistant"}]

for msg in st.session_state.messages:
    st.chat_message(msg['role']).write(msg['content'])

if prompt := st.chat_input():
    client = OpenAI()
    st.session_state.messages.append({"role":"user","content":prompt})
    st.chat_message('user').write(prompt)
    response = client.chat.completions.create(
        model='gpt-5-mini',
        messages=st.session_state.messages
    )

    msg = response.choices[0].message.content
    st.session_state.messages.append({"role":"assistant","content":msg})
    st.chat_message('assistant').write(msg)