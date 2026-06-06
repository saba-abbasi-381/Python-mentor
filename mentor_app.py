import streamlit as st
from python_mentor import python_mentor

st.title("Python Mentor")
st.header("Your personal AI guide to learn, understand and master python!")

prompt = st.text_input("Ask your question here...")

if st.button("send"):
    result = python_mentor(prompt)
    st.success(result)
