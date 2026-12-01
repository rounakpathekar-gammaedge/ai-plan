from dispatcher import dispatch_tool


# Test calculator
result = dispatch_tool(
    "calculate",
    {"expression": "25 * 10"}
)
print("Calculator:", result)


# Test weather
result = dispatch_tool(
    "get_weather",
    {"city": "Indore"}
)
print("Weather:", result)


# Test knowledge
result = dispatch_tool(
    "search_knowledge",
    {"query": "What is the leave policy?"}
)
print("Knowledge:", result)


# Test date and time
result = dispatch_tool(
    "get_current_datetime",
    {}
)
print("Date & Time:", result)


# Test invalid tool
result = dispatch_tool(
    "unknown_tool",
    {}
)
print("Invalid Tool:", result)
