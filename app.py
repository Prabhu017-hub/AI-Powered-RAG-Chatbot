import streamlit as st

from document_processor import process_document
from vector_database import (
    create_vector_database,
    load_vector_database,
    save_vector_database
)
from rag_pipeline import ask_question


# --------------------------------
# PAGE CONFIGURATION
# --------------------------------

st.set_page_config(
    page_title="AI Document Chatbot",
    page_icon="🤖",
    layout="wide"
)


# --------------------------------
# SESSION STATE
# --------------------------------

if "vector_db" not in st.session_state:
    try:
        st.session_state.vector_db = load_vector_database()
    except Exception as e:
        st.session_state.vector_db = None
        st.warning(f"Could not load the saved document index: {e}")

if "messages" not in st.session_state:
    st.session_state.messages = []


# --------------------------------
# APPLICATION HEADER
# --------------------------------

st.title("🤖 AI-Powered Document Chatbot")

st.markdown(
    """
    Upload your PDF and Excel documents
    and ask questions using AI.

    **Powered by:** Llama 3.2 | Nomic Embeddings | FAISS
    """
)

st.divider()


# --------------------------------
# SIDEBAR - DOCUMENT UPLOAD
# --------------------------------

st.sidebar.header("📁 Upload Documents")

uploaded_files = st.sidebar.file_uploader(
    "Choose PDF or Excel files",
    type=["pdf", "xlsx", "xls"],
    accept_multiple_files=True
)


if uploaded_files:

    st.sidebar.success(
        f"{len(uploaded_files)} file(s) selected"
    )


# --------------------------------
# PROCESS DOCUMENTS
# --------------------------------

if st.sidebar.button(
    "🚀 Process Documents",
    use_container_width=True
):

    if not uploaded_files:

        st.sidebar.warning("Please upload documents first.")

    else:

        all_documents = []

        try:

            with st.spinner("Extracting document contents..."):

                for uploaded_file in uploaded_files:

                    documents = process_document(uploaded_file)

                    all_documents.extend(documents)

            if not all_documents:

                st.error(
                    "No readable text found in the uploaded documents."
                )

            else:

                with st.spinner(
                    "Creating embeddings and FAISS database..."
                ):

                    vector_db = create_vector_database(
                        all_documents
                    )

                    save_vector_database(vector_db)

                    st.session_state.vector_db = vector_db

                    st.session_state.messages = []

                st.sidebar.success(
                    "Documents processed successfully!"
                )

                st.success(
                    f"Successfully processed {len(all_documents)} document sections."
                )

        except Exception as e:

            st.error(f"Processing error: {e}")


# --------------------------------
# DATABASE STATUS
# --------------------------------

st.subheader("📚 Document Status")

if st.session_state.vector_db is not None:

    st.success("Your documents are ready for questions!")

else:

    st.info("Upload and process documents to start chatting.")


st.divider()


# --------------------------------
# CHAT INTERFACE
# --------------------------------

st.subheader("💬 Chat with Your Documents")


# Display previous messages
for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.markdown(message["content"])

        if message.get("sources"):

            with st.expander("View Sources"):

                for source in message["sources"]:

                    st.write(source)


# User question
question = st.chat_input(
    "Ask a question about your uploaded documents..."
)


if question:

    if st.session_state.vector_db is None:

        st.warning("Please upload and process documents first.")

    else:

        # Display user message
        st.session_state.messages.append({
            "role": "user",
            "content": question
        })

        with st.chat_message("user"):

            st.markdown(question)

        # Generate AI answer
        with st.chat_message("assistant"):

            with st.spinner("Llama 3.2 is thinking..."):

                try:

                    answer, sources = ask_question(
                        question,
                        st.session_state.vector_db
                    )

                    st.markdown(answer)

                    if sources:

                        with st.expander("📄 View Sources"):

                            for source in sources:

                                st.write(source)

                    st.session_state.messages.append({
                        "role": "assistant",
                        "content": answer,
                        "sources": sources
                    })

                except Exception as e:

                    st.error(f"Error generating answer: {e}")


# --------------------------------
# CLEAR CHAT
# --------------------------------

if st.sidebar.button("🗑️ Clear Chat"):

    st.session_state.messages = []

    st.rerun()