from tools.calculator import calculate


test_cases = [
    "25 + 10",
    "100 / 5",
    "245 * 18",
    "2 ** 5",
    "10 / 0",
    "5 + 3 * 2",
]

for expression in test_cases:
    result = calculate(expression)
    print(f"{expression} = {result}")
