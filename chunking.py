from langchain_text_splitters import RecursiveCharacterTextSplitter


def split_documents(documents, chunk_size=1000, chunk_overlap=200):
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap
    )

    chunks = []

    for document in documents:
        text_chunks = splitter.split_text(document["text"])

        for chunk_id, text in enumerate(text_chunks, start=1):
            chunks.append({
                "text": text,
                "source": document["source"],
                "page": document["page"],
                "chunk_id": chunk_id
            })

    return chunks