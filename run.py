from app.rag import ask_question

while True:
    question = input("\nAsk a pharma question (or type exit): ")

    if question.lower() == "exit":
        break

    answer = ask_question(question)

    print("\nAnswer:\n")
    print(answer)