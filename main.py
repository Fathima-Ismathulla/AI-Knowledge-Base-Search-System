

import streamlit as st
import os
import tempfile

from src.ingest import DocumentIngestion
from src.search_engine import SearchEngine
from src.rag import RAGSystem


st.set_page_config(
    page_title="AI Knowledge Base Search",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 AI Knowledge Base Search System")

st.write(
    "Upload your documents and ask questions "
    "using AI-powered semantic search."
)


# ==================================
# DOCUMENT UPLOAD
# ==================================

st.header("📁 Document Upload")

uploaded_files = st.file_uploader(
    "Upload PDF, DOCX or TXT files",
    type=["pdf", "docx", "txt"],
    accept_multiple_files=True
)

categories = [
    "Python",
    "AI/ML",
    "NumPy",
    "Pandas",
    "Company Policies",
    "Training Information",
    "Other"
]

category = st.selectbox(
    "Select Document Category",
    categories
)

if st.button("Process Documents"):

    if not uploaded_files:

        st.warning("Please upload at least one document.")

    else:

        try:

            ingestion = DocumentIngestion()

            for uploaded_file in uploaded_files:

                file_extension = os.path.splitext(
                    uploaded_file.name
                )[1].lower()

                temp_path = None

                try:

                    with tempfile.NamedTemporaryFile(
                        delete=False,
                        suffix=file_extension
                    ) as temp_file:

                        temp_file.write(
                            uploaded_file.getbuffer()
                        )

                        temp_path = temp_file.name

                    with st.spinner(
                        f"Processing {uploaded_file.name}..."
                    ):

                        result = ingestion.process_document(
                            temp_path,
                            category,
                            uploaded_file.name
                        )

                    status = result.get("status")

                    if status == "success":

                        st.success(
                            f"{uploaded_file.name} uploaded and processed successfully!"
                        )

                    elif status == "duplicate":

                        st.warning(
                            f"Duplicate document: {uploaded_file.name}. "
                            "This document is already in the knowledge base."
                        )

                    elif status == "empty":

                        st.warning(
                            f"{uploaded_file.name}: "
                            f"{result.get('message', 'No readable content found.')}"
                        )

                    else:

                        st.error(
                            f"Unexpected processing result for {uploaded_file.name}."
                        )

                except Exception as error:

                    st.error(
                        f"Error processing {uploaded_file.name}: {error}"
                    )

                finally:

                    if temp_path and os.path.exists(temp_path):
                        os.remove(temp_path)

        except Exception as error:

            st.error(
                f"Unable to initialize document processing: {error}"
            )


st.divider()


# ==================================
# AI KNOWLEDGE BASE SEARCH
# ==================================

st.header("🔍 Search Knowledge Base")

search_query = st.text_input(
    "Enter your question",
    placeholder="Example: What is Python used for?"
)

if st.button("Search"):

    if not search_query.strip():

        st.warning("Please enter a search question.")

    else:

        try:

            with st.spinner("Searching knowledge base..."):

                rag = RAGSystem()

                result = rag.generate_answer(search_query)

            st.subheader("🤖 AI Generated Answer")

            st.write(result["answer"])

            st.subheader("📚 Source Documents")

            if result["sources"]:

                for source in result["sources"]:
                    st.write(f"📄 {source}")

            else:

                st.info("No source documents found.")

        except Exception as error:

            st.error(
                f"Unable to generate AI answer: {error}"
            )


st.divider()


# ==================================
# SEMANTIC SEARCH RESULTS
# ==================================

st.header("📄 Retrieved Search Results")

if st.button("View Top 5 Search Results"):

    if not search_query.strip():

        st.warning("Please enter a search question first.")

    else:

        try:

            with st.spinner("Retrieving relevant documents..."):

                search_engine = SearchEngine()

                results = search_engine.search_documents(
                    search_query,
                    top_k=5
                )

            if results:

                for index, result in enumerate(results, start=1):

                    st.markdown(f"### Result {index}")

                    st.write(
                        "**Document:**",
                        result["document_name"]
                    )

                    st.write(
                        "**Category:**",
                        result["category"]
                    )

                    st.write(
                        "**Similarity:**",
                        round(result["similarity"], 2),
                        "%"
                    )

                    st.write("**Relevant Text:**")

                    st.write(result["document"])

                    st.divider()

            else:

                st.warning("No relevant documents found.")

        except Exception as error:

            st.error(f"Search error: {error}")


st.caption(
    "AI Knowledge Base Search System | "
    "Sentence Transformers | ChromaDB | Gemini API | Streamlit"
)
