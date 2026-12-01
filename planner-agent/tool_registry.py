from tools.calculator import calculate
from tools.datetime_tool import get_current_datetime
from tools.knowledge import search_knowledge
from tools.weather import get_weather


# Python functions mapped to tool names
TOOL_FUNCTIONS = {
    "calculate": calculate,
    "get_current_datetime": get_current_datetime,
    "search_knowledge": search_knowledge,
    "get_weather": get_weather,
}


# Tool descriptions and schemas for the LLM
TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "calculate",
            "description": "Calculate a mathematical expression.",
            "parameters": {
                "type": "object",
                "properties": {
                    "expression": {
                        "type": "string",
                        "description": "Mathematical expression, e.g. 25 * 10",
                    }
                },
                "required": ["expression"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "get_current_datetime",
            "description": "Get the current date and time in India.",
            "parameters": {
                "type": "object",
                "properties": {},
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "search_knowledge",
            "description": "Search predefined company policies and information.",
            "parameters": {
                "type": "object",
                "properties": {
                    "query": {
                        "type": "string",
                        "description": "Question about company policies.",
                    }
                },
                "required": ["query"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "get_weather",
            "description": "Get mock weather information for a supported city.",
            "parameters": {
                "type": "object",
                "properties": {
                    "city": {
                        "type": "string",
                        "description": "City name, e.g. Indore.",
                    }
                },
                "required": ["city"],
            },
        },
    },
]
