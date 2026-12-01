from tool_registry import TOOL_FUNCTIONS


EXPECTED_ARGUMENTS = {
    "calculate": {
        "expression": str,
    },
    "get_current_datetime": {},
    "search_knowledge": {
        "query": str,
    },
    "get_weather": {
        "city": str,
    },
}


def validate_arguments(tool_name: str, arguments: dict):
    expected = EXPECTED_ARGUMENTS.get(tool_name)

    if expected is None:
        return f"Error: No validation rules found for '{tool_name}'."

    if not isinstance(arguments, dict):
        return "Error: Arguments must be a dictionary."

    expected_keys = set(expected.keys())
    received_keys = set(arguments.keys())

    # Check for missing arguments
    missing = expected_keys - received_keys
    if missing:
        return f"Error: Missing arguments: {', '.join(missing)}."

    # Check for unexpected arguments
    unexpected = received_keys - expected_keys
    if unexpected:
        return f"Error: Unexpected arguments: {', '.join(unexpected)}."

    # Check argument types and empty values
    for key, expected_type in expected.items():
        value = arguments[key]

        if not isinstance(value, expected_type):
            return f"Error: Argument '{key}' must be of type {expected_type.__name__}."

        if isinstance(value, str) and not value.strip():
            return f"Error: Argument '{key}' cannot be empty."

    return None


def dispatch_tool(tool_name: str, arguments: dict):
    function = TOOL_FUNCTIONS.get(tool_name)

    if function is None:
        return f"Error: Tool '{tool_name}' does not exist."

    validation_error = validate_arguments(tool_name, arguments)

    if validation_error:
        return validation_error

    try:
        result = function(**arguments)
        return result

    except Exception as e:
        return f"Tool execution failed: {e}"