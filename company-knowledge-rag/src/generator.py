import os

from dotenv import load_dotenv
from groq import Groq


# Load environment variables
load_dotenv()


# Initialize Groq client
client = Groq(api_key=os.getenv("GROQ_API_KEY"))


def generate_answer(query, retrieved_chunks):

    # Prepare context from retrieved chunks
    context = "\n\n".join(
        chunk.to_dict()["text"]
        for chunk in retrieved_chunks
    )

    # Send context and question to LLM
    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=[
            {
                "role": "system",
                "content": (
                    "You are NovaTech Solutions' company policy assistant. "
                    "Answer questions using only the provided policy context. "
                    "If the context does not contain the answer, "
                    "say that you could not find the answer in the company policies. "
                    "Do not invent policy information."
                )
            },
            {
                "role": "user",
                "content": (
                    f"Context:\n{context}\n\n"
                    f"Question: {query}"
                )
            }
        ],
        temperature=0
    )

    return response.choices[0].message.content
