from vector_store import load_vector_store


def retrieve_documents(question, k=3):

    vector_store = load_vector_store()

    results = vector_store.similarity_search(
        question,
        k=k
    )

    return results