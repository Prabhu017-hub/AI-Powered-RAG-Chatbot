from langchain_ollama import ChatOllama
from config import OLLAMA_BASE_URL, OLLAMA_CHAT_MODEL
from vector_database import (
    load_vector_database,
    search_documents
)


llm = ChatOllama(
    model=OLLAMA_CHAT_MODEL,
    base_url=OLLAMA_BASE_URL,
    temperature=0
)


# Generate answer using RAG
def ask_question(question, vector_db=None):

    # Load FAISS database if not provided
    if vector_db is None:
        vector_db = load_vector_database()

    if vector_db is None:
        return "Please upload and process documents first.", []

    # Retrieve relevant documents
    relevant_docs = search_documents(
        vector_db,
        question
    )

    if not relevant_docs:
        return "No relevant information found.", []

    # Prepare context
    context = ""

    for doc in relevant_docs:
        context += doc.page_content + "\n\n"

    # Create prompt
    prompt = f"""
    You are an intelligent document assistant.

    Answer the user's question using ONLY the
    information provided in the context.
    Respond in plain language. Do not include source
    code, scripts, or code blocks. If the user asks for
    code, explain the answer without showing code.

    If the answer is not available in the context,
    clearly say that the information is not available
    in the uploaded documents.

    CONTEXT:
    {context}

    USER QUESTION:
    {question}

    ANSWER:
    """

    # Generate response
    response = llm.invoke(prompt)

    answer = response.content

    # Collect source information
    sources = []

    for doc in relevant_docs:

        source_info = {
            "source": doc.metadata.get("source", "Sample document"),
            "page": doc.metadata.get("page"),
            "sheet": doc.metadata.get("sheet"),
            "row": doc.metadata.get("row")
        }

        sources.append(source_info)

    return answer, sources