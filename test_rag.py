from rag import ask_question


question = "What is Retrieval-Augmented Generation?"


answer, sources = ask_question(
    question,
    k=3
)


print("\n==============================")
print("QUESTION")
print("==============================")
print(question)


print("\n==============================")
print("ANSWER")
print("==============================")
print(answer)


print("\n==============================")
print("SOURCES")
print("==============================")


for i, source in enumerate(sources, start=1):

    print(f"\nSource {i}")
    print("Document:", source.metadata.get("source"))
    print("Page:", source.metadata.get("page"))
    print("Chunk ID:", source.metadata.get("chunk_id"))

    print("Excerpt:")
    print(source.page_content[:300])