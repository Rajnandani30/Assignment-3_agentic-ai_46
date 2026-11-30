from retrieval import retrieve_documents


question = "What is Retrieval-Augmented Generation?"


results = retrieve_documents(
    question,
    k=3
)


print("Question:")
print(question)

print("\nTop 3 Retrieved Chunks:")


for i, result in enumerate(results, start=1):

    print("\n==============================")
    print("Result:", i)

    print("Source:", result.metadata.get("source"))
    print("Page:", result.metadata.get("page"))
    print("Chunk ID:", result.metadata.get("chunk_id"))

    print("\nRetrieved Text:")
    print(result.page_content)