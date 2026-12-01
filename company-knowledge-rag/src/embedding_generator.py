from sentence_transformers import SentenceTransformer
from document_loader import load_documents
from chunker import create_chunks


# Load embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")


# Load documents
documents = load_documents()


# Generate chunks
chunks = create_chunks(documents)


# Extract text from all chunks
texts = [chunk["text"] for chunk in chunks]


# Generate embeddings
embeddings = model.encode(texts, show_progress_bar=True)


# Inspect results
print("\nTotal documents:", len(documents))
print("Total chunks:", len(chunks))
print("Total embeddings:", len(embeddings))
print("Dimensions of each embedding:", len(embeddings[0]))

print("\nFirst chunk ID:", chunks[0]["chunk_id"])
print("First chunk text:", texts[0])
print("First embedding (first 10 values):", embeddings[0][:10])
