from embedding_generator import model, chunks, embeddings
from pinecone_client import pc


# Connect to our existing index
index = pc.index("company-knowledge")


# Prepare records for Pinecone
records = []

for chunk, embedding in zip(chunks, embeddings):

    metadata = chunk["metadata"].copy()

    # Convert date into a string
    metadata["effective_date"] = str(metadata["effective_date"])

    record = {
        "_id": chunk["chunk_id"],
        "embedding": embedding.tolist(),
        "text": chunk["text"],
        **metadata
    }

    records.append(record)


# Upload records
response = index.documents.upsert(
    namespace="company-policies",
    documents=records
)


print("Total records prepared:", len(records))
print("Upload response:", response)
