from dotenv import load_dotenv
from pinecone import Pinecone


# Load API key
load_dotenv()


# Connect to Pinecone
pc = Pinecone()


# Index name
INDEX_NAME = "company-knowledge"


# Check whether index already exists
existing_indexes = [index.name for index in pc.indexes.list()]

if INDEX_NAME not in existing_indexes:

    # Create index
    pc.indexes.create(
        name=INDEX_NAME,
        schema={
            "fields": {
                "embedding": {
                    "type": "dense_vector",
                    "dimension": 384,
                    "metric": "cosine"
                }
            }
        }
    )

    print("Index created successfully!")

else:
    print("Index already exists!")


# Verify index
index_description = pc.indexes.describe(INDEX_NAME)

print("\nIndex name:", INDEX_NAME)
print("Index ready:", index_description.status.ready)
print("Index details:", index_description)
