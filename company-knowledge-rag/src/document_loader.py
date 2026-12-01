
from pathlib import Path
import yaml


DATA_DIR = Path("data/raw/company_policies")

REQUIRED_FIELDS = [
    "document_id",
    "document_title",
    "version",
    "status",
    "effective_date",
    "department",
]


def validate_metadata(metadata, file_name):
    if not isinstance(metadata, dict):
        raise ValueError(f"Metadata must be a dictionary: {file_name}")

    missing_fields = [
        field for field in REQUIRED_FIELDS
        if field not in metadata or metadata[field] is None
    ]

    if missing_fields:
        raise ValueError(
            f"{file_name} is missing metadata: {missing_fields}"
        )

    for field in ["document_id", "document_title", "department"]:
        if not isinstance(metadata[field], str) or not metadata[field].strip():
            raise ValueError(
                f"{field} must be a non-empty string: {file_name}"
            )

    if not isinstance(metadata["version"], int) or metadata["version"] < 1:
        raise ValueError(
            f"Version must be a positive integer: {file_name}"
        )

    if metadata["status"] not in ["current", "superseded"]:
        raise ValueError(
            f"Invalid status in {file_name}: {metadata['status']}"
        )


def load_documents():
    documents = []

    for file_path in DATA_DIR.glob("*.md"):
        if file_path.name == "README.md":
            continue

        raw_text = file_path.read_text(encoding="utf-8")
        parts = raw_text.split("---", 2)

        if len(parts) != 3:
            raise ValueError(
                f"Invalid document format: {file_path.name}"
            )

        metadata = yaml.safe_load(parts[1])
        content = parts[2].strip()

        validate_metadata(metadata, file_path.name)

        if not content:
            raise ValueError(
                f"Document content is empty: {file_path.name}"
            )

        documents.append({
            "file_name": file_path.name,
            "metadata": metadata,
            "text": content
        })

    return documents


if __name__ == "__main__":
    docs = load_documents()

    print(f"Total valid documents loaded: {len(docs)}")

    for doc in docs:
        print(f"\nFile: {doc['file_name']}")
        print(f"Document ID: {doc['metadata']['document_id']}")
        print(f"Status: {doc['metadata']['status']}")
        print(f"Version: {doc['metadata']['version']}")
        print(f"Characters: {len(doc['text'])}")

