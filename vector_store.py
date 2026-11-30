from pathlib import Path

from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings


MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"

PROJECT_DIR = Path(__file__).resolve().parent
VECTORSTORE_PATH = PROJECT_DIR / "vectorstore"


def get_embedding_model():

    return HuggingFaceEmbeddings(
        model_name=MODEL_NAME
    )


def create_vector_store(chunks):

    embedding_model = get_embedding_model()

    texts = [chunk["text"] for chunk in chunks]

    metadatas = [
        {
            "source": chunk["source"],
            "page": chunk["page"],
            "chunk_id": chunk["chunk_id"]
        }
        for chunk in chunks
    ]

    vector_store = FAISS.from_texts(
        texts=texts,
        embedding=embedding_model,
        metadatas=metadatas
    )

    return vector_store


def save_vector_store(vector_store):

    VECTORSTORE_PATH.mkdir(
        parents=True,
        exist_ok=True
    )

    vector_store.save_local(
        str(VECTORSTORE_PATH)
    )


def load_vector_store():

    embedding_model = get_embedding_model()

    vector_store = FAISS.load_local(
        str(VECTORSTORE_PATH),
        embedding_model,
        allow_dangerous_deserialization=True
    )

    return vector_store
