import streamlit as st

from document_processor import extract_text
from chunking import split_documents
from vector_store import create_vector_store, save_vector_store
from rag import ask_question


# ============================================================
# PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="Document Q&A System",
    page_icon="📚",
    layout="wide"
)


# ============================================================
# TITLE
# ============================================================

st.title("📚 Document Q&A System")

st.write(
    "Upload PDF or DOCX documents and ask questions "
    "using Retrieval-Augmented Generation."
)


# ============================================================
# SESSION STATE
# ============================================================

if "chat_history" not in st.session_state:
    st.session_state["chat_history"] = []

if "documents_processed" not in st.session_state:
    st.session_state["documents_processed"] = False


# ============================================================
# SIDEBAR SETTINGS
# ============================================================

st.sidebar.header("⚙️ Settings")


chunk_size = st.sidebar.slider(
    "Chunk Size",
    min_value=200,
    max_value=2000,
    value=500,
    step=100
)


chunk_overlap = st.sidebar.slider(
    "Chunk Overlap",
    min_value=0,
    max_value=500,
    value=100,
    step=50
)


top_k = st.sidebar.slider(
    "Top-K Results",
    min_value=1,
    max_value=10,
    value=3,
    step=1
)


# ============================================================
# FILE UPLOAD
# ============================================================

st.header("📄 Upload Documents")


uploaded_files = st.file_uploader(
    "Choose PDF or DOCX files",
    type=["pdf", "docx"],
    accept_multiple_files=True
)


if uploaded_files:

    st.success(
        f"{len(uploaded_files)} file(s) uploaded successfully!"
    )


    # ========================================================
    # PROCESS DOCUMENTS
    # ========================================================

    if st.button("⚙️ Process Documents"):

        all_chunks = []

        progress = st.progress(0)

        total_files = len(uploaded_files)


        for index, file in enumerate(uploaded_files):

            try:

                # Extract text
                documents = extract_text(file)


                # Create chunks
                chunks = split_documents(
                    documents,
                    chunk_size=chunk_size,
                    chunk_overlap=chunk_overlap
                )


                all_chunks.extend(chunks)


                # Update progress
                progress.progress(
                    int(((index + 1) / total_files) * 100)
                )


            except Exception as e:

                st.error(
                    f"Error processing {file.name}: {e}"
                )


        # ====================================================
        # CREATE FAISS VECTOR STORE
        # ====================================================

        if all_chunks:

            try:

                vector_store = create_vector_store(
                    all_chunks
                )


                save_vector_store(
                    vector_store
                )


                st.session_state["documents_processed"] = True


                # Clear old chat history when new documents
                # are processed
                st.session_state["chat_history"] = []


                st.success(
                    f"Successfully created {len(all_chunks)} "
                    "chunks and stored them in FAISS."
                )


            except Exception as e:

                st.error(
                    f"Error creating FAISS vector store: {e}"
                )


# ============================================================
# QUESTION ANSWERING
# ============================================================

if st.session_state.get(
    "documents_processed",
    False
):

    st.header("💬 Ask a Question")


    question = st.text_input(
        "Enter your question:"
    )


    if st.button("🔍 Ask Question"):

        if question.strip():

            with st.spinner(
                "Searching documents and generating answer..."
            ):

                try:

                    # =================================================
                    # RAG
                    # =================================================

                    answer, sources = ask_question(
                        question,
                        k=top_k
                    )


                    # =================================================
                    # SAVE CHAT HISTORY
                    # =================================================

                    st.session_state["chat_history"].append({

                        "question": question,

                        "answer": answer,

                        "sources": sources

                    })


                    # =================================================
                    # CURRENT ANSWER
                    # =================================================

                    st.subheader("💡 Answer")

                    st.write(answer)


                    # =================================================
                    # SOURCES
                    # =================================================

                    st.subheader("📚 Sources Used")


                    for i, source in enumerate(
                        sources,
                        start=1
                    ):

                        source_name = source.metadata.get(
                            "source",
                            "Unknown"
                        )


                        page = source.metadata.get(
                            "page",
                            "Unknown"
                        )


                        chunk_id = source.metadata.get(
                            "chunk_id",
                            "Unknown"
                        )


                        with st.expander(
                            f"Source {i}: "
                            f"{source_name} — "
                            f"Page {page}"
                        ):

                            st.write(
                                f"📄 **Document:** {source_name}"
                            )


                            st.write(
                                f"📑 **Page:** {page}"
                            )


                            st.write(
                                f"🔹 **Chunk ID:** {chunk_id}"
                            )


                            st.markdown(
                                "### Excerpt"
                            )


                            st.write(
                                source.page_content
                            )


                except Exception as e:

                    st.error(
                        f"Error generating answer: {e}"
                    )


        else:

            st.warning(
                "Please enter a question."
            )


# ============================================================
# CHAT HISTORY
# ============================================================

if st.session_state["chat_history"]:

    st.subheader("💬 Chat History")


    for i, chat in enumerate(
        st.session_state["chat_history"],
        start=1
    ):

        st.markdown(
            f"### 👤 Question {i}"
        )


        st.write(
            chat["question"]
        )


        st.markdown(
            "### 🤖 Answer"
        )


        st.write(
            chat["answer"]
        )


        # Show sources for each previous question
        if chat["sources"]:

            with st.expander(
                f"📚 View Sources for Question {i}"
            ):

                for j, source in enumerate(
                    chat["sources"],
                    start=1
                ):

                    source_name = source.metadata.get(
                        "source",
                        "Unknown"
                    )


                    page = source.metadata.get(
                        "page",
                        "Unknown"
                    )


                    chunk_id = source.metadata.get(
                        "chunk_id",
                        "Unknown"
                    )


                    st.write(
                        f"**Source {j}:** "
                        f"{source_name} — "
                        f"Page {page} — "
                        f"Chunk {chunk_id}"
                    )


                    st.write(
                        source.page_content
                    )


        st.divider()

        # ============================================================
# EXPORT Q&A SESSION
# ============================================================

if st.session_state["chat_history"]:

    st.subheader("📥 Export Q&A Session")

    export_text = "DOCUMENT Q&A SESSION\n"
    export_text += "=" * 60 + "\n\n"


    for i, chat in enumerate(
        st.session_state["chat_history"],
        start=1
    ):

        export_text += f"QUESTION {i}\n"
        export_text += "-" * 60 + "\n"
        export_text += chat["question"] + "\n\n"

        export_text += "ANSWER\n"
        export_text += "-" * 60 + "\n"
        export_text += chat["answer"] + "\n\n"

        export_text += "SOURCES\n"
        export_text += "-" * 60 + "\n"


        for j, source in enumerate(
            chat["sources"],
            start=1
        ):

            source_name = source.metadata.get(
                "source",
                "Unknown"
            )

            page = source.metadata.get(
                "page",
                "Unknown"
            )

            chunk_id = source.metadata.get(
                "chunk_id",
                "Unknown"
            )


            export_text += (
                f"{j}. {source_name} | "
                f"Page: {page} | "
                f"Chunk: {chunk_id}\n"
            )


        export_text += "\n"
        export_text += "=" * 60 + "\n\n"


    st.download_button(
        label="📥 Download Q&A Session",
        data=export_text,
        file_name="document_qa_session.txt",
        mime="text/plain"
    )