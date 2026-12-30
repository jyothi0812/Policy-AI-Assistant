from typing import TypedDict
from langgraph.graph import StateGraph, START, END
from langchain_pipeline import answer_policy

class AssistantState(TypedDict, total=False):
    question: str
    department: str
    answer: str

def route_question(state: AssistantState):
    # Simple keyword routing: no LLM call is needed here.
    question = state["question"].lower()
    if any(word in question for word in ["leave", "holiday", "hr", "vacation"]):
        return {"department": "hr"}
    if any(word in question for word in ["expense", "reimbursement", "finance", "travel"]):
        return {"department": "finance"}
    if any(word in question for word in ["laptop", "password", "it support", "technical"]):
        return {"department": "it"}
    return {"department": "unknown"}

def choose_path(state: AssistantState):
    return state["department"]

def hr_node(state: AssistantState):
    return {"answer": answer_policy(state["question"], "hr")}

def finance_node(state: AssistantState):
    return {"answer": answer_policy(state["question"], "finance")}

def it_node(state: AssistantState):
    return {"answer": answer_policy(state["question"], "it")}

def unknown_node(state: AssistantState):
    return {"answer": "Please ask about HR leave, finance expenses, or IT support."}

builder = StateGraph(AssistantState)
builder.add_node("route", route_question)
builder.add_node("hr", hr_node)
builder.add_node("finance", finance_node)
builder.add_node("it", it_node)
builder.add_node("unknown", unknown_node)
builder.add_edge(START, "route")
builder.add_conditional_edges("route", choose_path, {
    "hr": "hr", "finance": "finance", "it": "it", "unknown": "unknown"
})
for node in ["hr", "finance", "it", "unknown"]:
    builder.add_edge(node, END)
workflow = builder.compile()

def ask_question(question: str):
    return workflow.invoke({"question": question})
