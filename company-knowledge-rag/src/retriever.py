from sentence_transformers import SentenceTransformer
from pinecone import DenseVectorQuery

from pinecone_client import pc


# Load embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")


# Connect to Pinecone index
index = pc.index("company-knowledge")


def retrieve_documents(query, top_k=3):

    # Convert query into embedding
    query_embedding = model.encode(query)

    # Search Pinecone
    results = index.documents.search(
        namespace="company-policies",
        top_k=top_k,
        score_by=[
            DenseVectorQuery(
                field="embedding",
                values=query_embedding.tolist()
            )
        ],
        filter={"status": {"$eq": "current"}},
        include_fields=[
            "text",
            "document_title",
            "document_id",
            "version",
            "status"
        ]
    )

    return results.matches


