from agent import run_agent


def main():
    print("AI Agent started!")
    print("Type 'exit' to stop.\n")

    while True:
        user_query = input("You: ")

        if user_query.lower() == "exit":
            break

        answer = run_agent(user_query)

        print("\nAgent:", answer)
        print("-" * 50)


if __name__ == "__main__":
    main()
