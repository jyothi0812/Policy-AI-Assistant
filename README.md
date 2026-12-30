# Agentic AI Policy Assistant

A beginner-friendly policy question-answering application built with LangChain, LangGraph, Groq and Streamlit.

## How it works
1. LangGraph routes a question to HR, Finance, IT or an unknown branch using keywords.
2. LangChain loads the selected sample policy and connects a prompt to the Groq model.
3. The model answers from the supplied policy; Streamlit displays the result.

This is a simple routing workflow, not a vector database RAG system or an autonomous multi-agent system. Policies are fictional examples. Keyword routing is limited and can misclassify questions.

## Setup
Use Python 3.11. Create and activate a virtual environment, then install dependencies:

```bash
python -m venv venv
# Windows PowerShell:
.\\venv\\Scripts\\Activate.ps1
pip install -r requirements.txt
```

Copy `.env.example` to `.env` and add your Groq API key. Never commit `.env`. Set `GROQ_MODEL` to a model available in your Groq account.

Test in the terminal:
```bash
python test_agent.py
```

Run the interface:
```bash
streamlit run app.py
```

Example questions: How many annual leave days do employees get? How do I claim travel expenses? How do I reset my password?
