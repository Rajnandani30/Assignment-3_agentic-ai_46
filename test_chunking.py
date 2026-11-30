from document_processor import extract_text
from chunking import split_documents


with open("documents/sample_rag_lab.pdf", "rb") as file:
    documents = extract_text(file)


chunks = split_documents(
    documents,
    chunk_size=500,
    chunk_overlap=100
)


print("Number of extracted pages:", len(documents))
print("Number of chunks:", len(chunks))


for chunk in chunks:
    print("\n==============================")
    print("Chunk ID:", chunk["chunk_id"])
    print("Source:", chunk["source"])
    print("Page:", chunk["page"])
    print("Characters:", len(chunk["text"]))
    print("Text:")
    print(chunk["text"][:200])