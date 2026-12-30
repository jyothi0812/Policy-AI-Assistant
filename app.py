import streamlit as st
from langgraph_workflow import ask_question

st.set_page_config(page_title="AI Policy Assistant", page_icon="📄")
st.title("AI Policy Assistant")
st.write("Ask about HR leave, finance expenses, or IT support.")

question = st.text_input("Enter your question")
if st.button("Get Answer"):
    if not question.strip():
        st.warning("Please enter a question.")
    else:
        try:
            with st.spinner("Finding the answer..."):
                result = ask_question(question)
            st.write("Department:", result["department"].upper())
            st.write("Answer:", result["answer"])
        except Exception as error:
            st.error("Could not get an answer. Check your API key, model and internet connection.")
            st.caption(str(error))
