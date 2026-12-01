KNOWLEDGE_BASE = {
    "leave": "Employees receive 20 paid leaves annually. Leave requires manager approval.",
    "wfh": "Employees can work remotely up to 2 days per week with manager approval.",
    "expenses": "Employees can claim approved work expenses up to 5000 rupees per month.",
}


def search_knowledge(query: str):
    query = query.lower().strip()

    # Handle specific unsupported leave types first
    unsupported_topics = [
        "maternity leave",
        "paternity leave",
        "sick leave",
    ]

    for topic in unsupported_topics:
        if topic in query:
            return f"No relevant company information found for {topic}."

    # WFH policy
    if any(word in query for word in ["wfh", "remote", "work from home"]):
        return KNOWLEDGE_BASE["wfh"]

    # Expense policy
    if any(word in query for word in ["expense", "reimbursement"]):
        return KNOWLEDGE_BASE["expenses"]

    # General leave policy
    if "leave" in query:
        return KNOWLEDGE_BASE["leave"]

    return "No relevant company information found."