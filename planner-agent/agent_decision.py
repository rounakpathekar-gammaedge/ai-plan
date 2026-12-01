from llm_client import client, MODEL
from tool_registry import TOOLS


def ask_llm(user_query):
    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {
                "role": "system",
                "content": "You are a helpful AI assistant. Use available tools when they help answer the user accurately."
            },
            {
                "role": "user",
                "content": user_query
            }
        ],
        tools=TOOLS,
        tool_choice="auto",
    )

    return response.choices[0].message
