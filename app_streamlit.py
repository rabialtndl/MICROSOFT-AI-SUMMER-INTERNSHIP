"""
app_streamlit.py
----------------
Week 4 - Option B: a simple Streamlit-based web UI.

Run with (Foundry Local + streamlit must be installed):
    pip install streamlit
    streamlit run app_streamlit.py
"""

import streamlit as st

from answer import answer_query
from db import init_db, count_chunks

st.set_page_config(page_title="Network+ Study Assistant", page_icon="📚")

st.title("📚 Network+ Course Study Assistant")
st.caption("Runs fully offline, powered by Foundry Local. Answers are grounded in your MIS-252 course modules.")

init_db()
n_chunks = count_chunks()
if n_chunks == 0:
    st.warning(
        "The database looks empty. Run `python ingest.py` in your terminal to "
        "load your course modules, then refresh this page."
    )
else:
    st.caption(f"{n_chunks} document chunks loaded in the database.")

question = st.text_input("Ask a question:", placeholder="e.g. What is a subnet mask?")

if st.button("Ask") and question:
    with st.spinner("The local model is thinking..."):
        answer = answer_query(question)
    st.markdown("### Answer")
    st.write(answer)
