from agent_decision import ask_llm


queries = [
    "What is 250 multiplied by 18?",
    "What is the company's work from home policy?",
    "What is the weather in Indore?",
    "Say hello to me."
]

for query in queries:
    print("\nUser:", query)

    message = ask_llm(query)

    if message.tool_calls:
        for tool_call in message.tool_calls:
            print("Selected tool:", tool_call.function.name)
            print("Arguments:", tool_call.function.arguments)
    else:
        print("Direct answer:", message.content)
