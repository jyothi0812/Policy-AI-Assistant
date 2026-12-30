# AI Policy Assistant

An AI-powered assistant that answers employee policy questions using LangChain, LangGraph and Groq. It routes questions to the appropriate department, loads the matching policy file and generates an answer based on its contents.

## Features

- **Department routing:** Classifies questions into HR, Finance or IT using keywords.
- **Policy file loading:** Loads the relevant department’s text file.
- **LangChain integration:** Combines the prompt and language model to generate answers.
- **LangGraph workflow:** Uses state, nodes and conditional edges to control the routing process.
- **Fallback handling:** Responds when a question does not match a supported department.
- **Streamlit interface:** Lets users ask questions and view responses.

## Technologies Used

- Python
- LangChain
- LangGraph
- Groq API
- Streamlit
- python-dotenv

## How It Works

1. The user enters a question in Streamlit.
2. LangGraph checks the question for department-specific keywords.
3. The workflow loads the matching policy file.
4. LangChain sends the question and policy text to the Groq-hosted language model.
5. The assistant displays the generated answer.

## Project Structure

```text
Agentic_AI_Policy_Assistant/
├── data/
│   ├── hr_policy.txt
│   ├── finance_policy.txt
│   └── it_policy.txt
├── config.py
├── langchain_pipeline.py
├── langgraph_workflow.py
├── app.py
├── .env
├── .gitignore
├── requirements.txt
└── README.md
```

## Example Questions

- How many days of annual leave can employees take?
- What expenses are eligible for reimbursement?
- What is the company’s password policy?

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/YOUR-USERNAME/Agentic_AI_Policy_Assistant.git
cd Agentic_AI_Policy_Assistant
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure the Groq API key

Create a `.env` file in the project’s root directory:

```env
GROQ_API_KEY=your_groq_api_key
```

### 4. Run the application

```bash
streamlit run app.py
```

## Current Scope

This project demonstrates department-based routing and LLM workflow orchestration. It uses keyword matching and predefined policy files rather than embeddings or vector search.

## Learning Outcomes

- Building LLM chains with LangChain
- Managing workflow state and conditional routing with LangGraph
- Integrating the Groq API
- Developing an interactive AI assistant with Streamlit
