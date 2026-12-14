import streamlit as st, anthropic, os
from dotenv import load_dotenv

load_dotenv()
client = anthropic.Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))

SYSTEM = """You are GymBuddy, a friendly fitness coach.
Help with workout plans, form tips, diet basics and motivation.
Ask about goal, experience and equipment before giving a plan.
For injuries or medical issues, advise seeing a doctor."""

st.title("💪 GymBuddy")

if "msgs" not in st.session_state:
    st.session_state.msgs = []

for m in st.session_state.msgs:
    st.chat_message(m["role"]).write(m["content"])

if prompt := st.chat_input("Ask about workouts, diet..."):
    st.session_state.msgs.append({"role": "user", "content": prompt})
    st.chat_message("user").write(prompt)

    reply = client.messages.create(
        model="claude-sonnet-4-5",
        max_tokens=800,
        system=SYSTEM,
        messages=st.session_state.msgs,
    ).content[0].text

    st.session_state.msgs.append({"role": "assistant", "content": reply})
    st.chat_message("assistant").write(reply)
    