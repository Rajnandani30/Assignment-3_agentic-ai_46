from document_processor import extract_text
from chunking import split_documents
from embeddings import generate_embeddings


# Extract the PDF
with open("documents/sample_rag_lab.pdf", "rb") as file:
    documents = extract_text(file)


# Create chunks
chunks = split_documents(
    documents,
    chunk_size=500,
    chunk_overlap=100
)


# Get the text from each chunk
texts = [chunk["text"] for chunk in chunks]


# Generate embeddings
embeddings = generate_embeddings(texts)


print("Number of chunks:", len(chunks))
print("Number of embeddings:", len(embeddings))
print("Embedding dimension:", len(embeddings[0]))
print("First embedding:")
print(embeddings[0])