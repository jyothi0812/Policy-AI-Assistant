from langgraph_workflow import ask_question

if __name__ == "__main__":
    question = input("Enter your policy question: ")
    result = ask_question(question)
    print("Department:", result["department"])
    print("Answer:", result["answer"])
