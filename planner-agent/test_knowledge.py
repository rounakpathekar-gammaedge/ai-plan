from tools.knowledge import search_knowledge

questions = [
    "What is our maternity leave policy?",
    "What is our WFH policy?",
    "What is our expense policy?",
    "What is our leave policy?",
    "What is our paternity leave policy?",
]

for question in questions:
    print("\nQuestion:", question)
    print("Result:", search_knowledge(question))
