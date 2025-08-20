# app.py
import streamlit as st
import requests

st.set_page_config(page_title="Agricultural Assistant", layout="wide")
st.title("🌱 Agricultural Assistant")

if "chat" not in st.session_state:
    st.session_state.chat = []

user_input = st.text_input("Ask a question:")
if st.button("Send") and user_input:
    payload = {"query": user_input, "history": st.session_state.chat}
    resp = requests.post("http://localhost:8000/query", json=payload)

    if resp.status_code == 200:
        data = resp.json()
        st.session_state.chat.append({"user": user_input, "bot": {"answer": data["answer"]}})
        st.write("**Assistant:**", data["answer"])
        with st.expander("Sources"):
            st.json(data["sources"])
    else:
        st.error("Error: " + resp.text)
