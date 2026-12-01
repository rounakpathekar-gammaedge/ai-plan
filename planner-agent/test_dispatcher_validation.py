from dispatcher import dispatch_tool

print("\n--- Test 1: Valid weather argument ---")
print(dispatch_tool("get_weather", {"city": "Indore"}))

print("\n--- Test 2: Missing city ---")
print(dispatch_tool("get_weather", {}))

print("\n--- Test 3: Unexpected argument ---")
print(dispatch_tool("get_weather", {
    "city": "Indore",
    "password": "123"
}))

print("\n--- Test 4: Wrong argument type ---")
print(dispatch_tool("get_weather", {"city": 123}))

print("\n--- Test 5: Empty city ---")
print(dispatch_tool("get_weather", {"city": "   "}))

print("\n--- Test 6: Valid calculator input ---")
print(dispatch_tool("calculate", {"expression": "25 * 10"}))

print("\n--- Test 7: Unknown tool ---")
print(dispatch_tool("unknown_tool", {}))

print("\n--- Test 8: Date tool with unexpected argument ---")
print(dispatch_tool("get_current_datetime", {"city": "Indore"}))
