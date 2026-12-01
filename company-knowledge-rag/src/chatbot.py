from retriever import retrieve_documents
from generator import generate_answer


def main():

    query = input("\nAsk NovaTech Policy Assistant: ")

    # Retrieve relevant chunks
    retrieved_chunks = retrieve_documents(query)

    # Generate answer using retrieved context
    answer = generate_answer(query, retrieved_chunks)

    # Display final answer
    print("\nAnswer:")
    print(answer)


if __name__ == "__main__":
    main()
