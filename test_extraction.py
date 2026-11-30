from document_processor import extract_text


with open("documents/sample_rag_lab.pdf", "rb") as file:
    documents = extract_text(file)


print("Number of pages extracted:", len(documents))

for document in documents:
    print("\n-----------------------------")
    print("Source:", document["source"])
    print("Page:", document["page"])
    print("Text preview:")
    print(document["text"][:300])