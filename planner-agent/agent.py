
import json

from llm_client import client, MODEL
from tool_registry import TOOLS
from dispatcher import dispatch_tool

SYSTEM_PROMPT = """
You are a helpful AI agent.

You can use tools to perform calculations, retrieve date and time,
search company information, and check mock weather.

Use tools when necessary.
If a task requires multiple steps, perform them step by step.
Use tool results to produce your final answer.
Do not invent tool results.

GUARDRAILS:

1. For company policies, answer only using information returned
   by the company knowledge tool.

2. If the knowledge tool returns "No relevant company information found",
   clearly tell the user that the information is unavailable.

3. Never invent, assume, or fill in missing company policy details
   using your general knowledge.

4. If the retrieved information does not answer the user's question,
   acknowledge that the information is insufficient.

5. For other tools, do not invent tool results.

6. If a tool returns an error or unavailable result, explain the
   limitation instead of pretending the tool succeeded.
"""


def run_agent(user_query, max_iterations=5):

    messages = [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": user_query},
    ]

    for iteration in range(max_iterations):

        print(f"\n--- Agent iteration {iteration + 1} ---")

        response = client.chat.completions.create(
            model=MODEL,
            messages=messages,
            tools=TOOLS,
            tool_choice="auto",
        )

        message = response.choices[0].message

        if not message.tool_calls:
            return message.content

        messages.append(message.model_dump(exclude_none=True))

        for tool_call in message.tool_calls:

            tool_name = tool_call.function.name
            arguments = json.loads(tool_call.function.arguments)

            print("Tool selected:", tool_name)
            print("Arguments:", arguments)

            result = dispatch_tool(tool_name, arguments)

            print("Tool result:", result)

            # Programmatic company policy abstention guardrail
            if (
                tool_name == "search_knowledge"
                and isinstance(result, str)
                and result.startswith(
                    "No relevant company information found"
                )
            ):
                return (
                    "I couldn't find relevant information in the "
                    "company knowledge base, so I don't want to guess."
                )

            messages.append({
                "role": "tool",
                "tool_call_id": tool_call.id,
                "content": json.dumps(result, default=str),
            })

    # Maximum iteration handling (outside the for loop)
    messages.append({
        "role": "user",
        "content": (
            "The tool execution limit has been reached. "
            "Provide the best final answer using only the information "
            "already available in the conversation. Do not request "
            "or execute any more tools. If the task is incomplete, "
            "clearly explain what remains incomplete."
        ),
    })

    final_response = client.chat.completions.create(
        model=MODEL,
        messages=messages,
        tool_choice="none",
    )

    return final_response.choices[0].message.content
