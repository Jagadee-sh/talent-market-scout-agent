"""Minimal Streamlit UI - Good to have, not required for core score.
Run: streamlit run app.py
Shows graph steps, pause for clarifying questions, and brief."""
import streamlit as st, json
from langgraph.types import Command
from src.graph import graph

st.title("Talent Market Scout Agent")
st.caption("Evidence-backed market brief for CSMs. Every number traces to real Adzuna postings.")

role = st.text_input("Role", "Data Analyst")
location = st.text_input("Location", "Bangalore")
thread_id = st.text_input("Thread ID", "ui-run-1")
if st.button("Run Scout"):
    config = {"configurable": {"thread_id": thread_id}}
    with st.spinner("Searching and analysing..."):
        result = graph.invoke({"role": role, "location": location, "run_notes": []}, config=config)
    st.session_state["config"] = config
    st.session_state["result"] = result
    # If paused, show questions
    state = graph.get_state(config)
    qs = state.values.get("clarifying_questions", [])
    if not result.get("brief") and qs:
        st.warning("Clarification needed")
        for i, q in enumerate(qs):
            st.session_state[f"q{i}"] = st.text_input(q, key=f"qq{i}")
        if st.button("Submit answers"):
            answers = {qs[i]: st.session_state.get(f"q{i}", "") for i in range(len(qs))}
            result2 = graph.invoke(Command(resume={"answers": answers}), config=config)
            st.session_state["result"] = result2
            st.rerun()
    elif result.get("brief"):
        st.json(result["brief"])

if "result" in st.session_state and st.session_state["result"].get("brief"):
    st.subheader("Market Brief")
    st.json(st.session_state["result"]["brief"])
