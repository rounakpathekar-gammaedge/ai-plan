from pinecone_client import pc


# Connect to our index
index = pc.index("company-knowledge")


# List records in our namespace
records = index.documents.list(namespace="company-policies")

record_ids = [record.id for record in records]


# Display results
print("Total records found:", len(record_ids))
print("\nFirst 5 record IDs:")

for record_id in record_ids[:5]:
    print(record_id)
