from document_processor import extract_text
from chunking import split_documents
from vector_store import create_vector_store, save_vector_store


# 1. Extract the PDF
with open("documents/sample_rag_lab.pdf", "rb") as file:
    documents = extract_text(file)


# 2. Create chunks
chunks = split_documents(
    documents,
    chunk_size=500,
    chunk_overlap=100
)


print("Number of chunks:", len(chunks))


# 3. Create FAISS vector store
vector_store = create_vector_store(chunks)

print("FAISS vector store created successfully!")


# 4. Save FAISS index
save_vector_store(vector_store)

print("FAISS vector store saved successfully!")