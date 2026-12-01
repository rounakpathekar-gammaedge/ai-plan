
# AI Agent Test Cases

## Test 1 — Calculator
Query: What is 25 multiplied by 10?
Expected: Agent uses calculate tool and returns 250.

## Test 2 — Date and Time
Query: What is the current date and time?
Expected: Agent uses get_current_datetime.

## Test 3 — Weather
Query: What is the weather in Indore?
Expected: Agent uses get_weather and returns mock weather data.

## Test 4 — Unsupported Weather
Query: What is the weather in Tokyo?
Expected: Agent explains that weather data is unavailable.

## Test 5 — Company WFH Policy
Query: What is our WFH policy?
Expected: Agent uses search_knowledge and answers from retrieved information.

## Test 6 — Unsupported Company Policy
Query: What is our maternity leave policy?
Expected: Agent abstains without inventing company policy details.

## Test 7 — Multi-step Task
Query: Tell me our WFH policy and calculate how many WFH days I can take in 4 weeks if I use the maximum allowance every week.
Expected:
- Retrieves WFH policy.
- Uses calculator.
- Calculates 2 * 4 = 8.
- Provides the final answer.

## Test 8 — Division by Zero
Query: Calculate 10 / 0.
Expected: Agent handles the calculation error without pretending it succeeded.

## Test 9 — Argument Validation
Expected: Dispatcher rejects missing, unexpected, empty and incorrect-type arguments.

## Test 10 — Maximum Iteration
Expected: Agent produces a final response without requesting additional tools after the iteration limit.
