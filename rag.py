from dotenv import load_dotenv
from langchain_groq import ChatGroq

from retrieval import retrieve_documents


load_dotenv()


def build_rag_prompt(question, retrieved_documents):

    context_parts = []

    for i, document in enumerate(retrieved_documents, start=1):

        source = document.metadata.get("source", "Unknown")
        page = document.metadata.get("page", "Unknown")
        chunk_id = document.metadata.get("chunk_id", "Unknown")

        context_parts.append(
            f"""
[Source {i}]
Document: {source}
Page: {page}
Chunk ID: {chunk_id}

Content:
{document.page_content}
"""
        )

    context = "\n".join(context_parts)

    prompt = f"""
You are a document question-answering assistant.

Answer the user's question using ONLY the information provided
in the retrieved document context.

Do not use outside knowledge.

If the answer cannot be found in the provided context,
clearly say that the information was not found in the uploaded
documents.

Give a clear and concise answer.

After the answer, provide a Sources section listing the relevant
document name and page number.

Retrieved Document Context:
{context}

User Question:
{question}

Answer:
"""

    return prompt


def ask_question(question, k=3):

    # Step 1: Retrieve relevant documents
    retrieved_documents = retrieve_documents(
        question,
        k=k
    )

    # Step 2: Build the RAG prompt
    prompt = build_rag_prompt(
        question,
        retrieved_documents
    )

    # Step 3: Create the LLM
    llm = ChatGroq(
        model="openai/gpt-oss-20b",
        temperature=0
    )

    # Step 4: Generate the answer
    response = llm.invoke(prompt)

    # Step 5: Return answer and retrieved sources
    return response.content, retrieved_documents