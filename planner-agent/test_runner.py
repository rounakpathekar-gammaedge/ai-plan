
from contextlib import redirect_stdout
from io import StringIO

from agent import run_agent


TEST_CASES = [
    {
        "name": "Calculator",
        "query": "What is 25 multiplied by 10?",
        "checks": ["calculate", "250"],
    },
    {
        "name": "Date and Time",
        "query": "What is the current date and time?",
        "checks": ["get_current_datetime"],
    },
    {
        "name": "Weather - Indore",
        "query": "What is the weather in Indore?",
        "checks": ["get_weather", "Sunny, 28°C"],
    },
    {
        "name": "Weather - Unavailable",
        "query": "What is the weather in Tokyo?",
        "checks": ["get_weather", "not available"],
    },
    {
        "name": "WFH Policy",
        "query": "What is our WFH policy?",
        "checks": ["search_knowledge", "2 days per week"],
    },
    {
        "name": "Abstention - Maternity",
        "query": "What is our maternity leave policy?",
        "checks": [
            "search_knowledge",
            "I couldn't find relevant information",
        ],
        "max_iterations": 1,
    },
    {
        "name": "Multi-step Task",
        "query": (
            "Tell me our WFH policy and calculate how many WFH "
            "days I can take in 4 weeks if I use the maximum "
            "allowance every week."
        ),
        "checks": ["search_knowledge", "calculate", "8"],
    },
    {
        "name": "Division by Zero",
        "query": "Calculate 10 / 0.",
        "checks": ["calculate", "division by zero"],
    },
]


def run_tests():

    passed = 0
    failed = 0

    print("=" * 60)
    print("AI AGENT EVALUATION")
    print("=" * 60)

    for test in TEST_CASES:

        print(f"\nRunning: {test['name']}")

        captured_output = StringIO()

        try:
            with redirect_stdout(captured_output):
                answer = run_agent(
                    test["query"],
                    max_iterations=test.get("max_iterations", 5),
                )

            trace = captured_output.getvalue()

            combined_result = (
                trace + "\n" + str(answer)
            ).lower()

            missing_checks = [
                check
                for check in test["checks"]
                if check.lower() not in combined_result
            ]

            if missing_checks:
                failed += 1
                print("FAIL")
                print("Missing expected checks:", missing_checks)
                print("\nAgent execution trace:")
                print(trace)

            else:
                passed += 1
                print("PASS")

            print("Agent answer:", answer)

        except Exception as e:
            failed += 1
            print("FAIL")
            print("Error:", e)

    print("\n" + "=" * 60)
    print(f"Total tests: {len(TEST_CASES)}")
    print(f"Passed: {passed}")
    print(f"Failed: {failed}")
    print("=" * 60)


if __name__ == "__main__":
    run_tests()
