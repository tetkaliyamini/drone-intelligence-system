import streamlit as st
import requests

BACKEND_URL = "http://127.0.0.1:8000"

st.set_page_config(page_title="Drone Intelligence System", layout="wide")

st.title("🚁 Drone Intelligence System (India)")
st.caption("AI-powered drone knowledge & calculation platform")

st.success("Backend connected at http://127.0.0.1:8000")
st.divider()
st.subheader("💬 Ask Drone AI")

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

query = st.text_input("Ask a question about drones in India:")

if st.button("Ask AI"):
    if query.strip():
        response = requests.post(
            f"{BACKEND_URL}/chat",
            params={"query": query}
        ).json()

        st.session_state.chat_history.append({
            "question": query,
            "answer": response.get("answer"),
            "sources": response.get("sources")
        })

for chat in reversed(st.session_state.chat_history):
    st.markdown(f"**🧑 You:** {chat['question']}")
    st.markdown(f"**🤖 AI:** {chat['answer']}")
    st.caption("Sources: " + ", ".join(chat["sources"]))
    st.divider()
