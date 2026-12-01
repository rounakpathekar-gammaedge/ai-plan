import re

from document_loader import load_documents


def split_into_sections(text):
    headings = list(re.finditer(r"(?m)^##\s+", text))

    if not headings:
        return [text.strip()]

    sections = []

    for i, heading in enumerate(headings):
        start = heading.start()

        if i + 1 < len(headings):
            end = headings[i + 1].start()
        else:
            end = len(text)

        section = text[start:end].strip()

        if section:
            sections.append(section)

    return sections


def create_chunks(documents):
    chunks = []

    for document in documents:
        sections = split_into_sections(document["text"])

        for index, section in enumerate(sections, start=1):
            chunk = {
                "chunk_id": (
                    f"{document['metadata']['document_id']}-"
                    f"chunk-{index}"
                ),
                "text": section,
                "metadata": document["metadata"].copy()
            }

            chunk["metadata"]["chunk_index"] = index

            chunks.append(chunk)

    return chunks


if __name__ == "__main__":
    documents = load_documents()
    chunks = create_chunks(documents)

    print(f"Total documents: {len(documents)}")
    print(f"Total chunks: {len(chunks)}")

    for chunk in chunks[:3]:
        print("\n" + "=" * 50)
        print(f"Chunk ID: {chunk['chunk_id']}")
        print(f"Metadata: {chunk['metadata']}")
        print(f"Content:\n{chunk['text']}")
