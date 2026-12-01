from tool_registry import TOOLS, TOOL_FUNCTIONS


print("Available tools:\n")

for tool in TOOLS:
    name = tool["function"]["name"]
    description = tool["function"]["description"]

    print(f"Tool: {name}")
    print(f"Description: {description}")
    print("-" * 40)


print("\nPython functions registered:")

for name, function in TOOL_FUNCTIONS.items():
    print(name, "->", function.__name__)
