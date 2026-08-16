from app.rag_pipeline import ask_question


def main():

    print("🤖 LangChain Documentation Assistant")
    print("Type 'exit' to quit\n")


    while True:

        question = input("You: ")


        if question.lower() == "exit":
            print("Goodbye!")
            break


        answer = ask_question(question)


        print("\nBot:")
        print(answer)
        print()


if __name__ == "__main__":
    main()