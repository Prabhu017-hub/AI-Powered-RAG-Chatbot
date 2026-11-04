from langchain_ollama import OllamaEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_text_splitters import RecursiveCharacterTextSplitter
from config import OLLAMA_BASE_URL, OLLAMA_EMBEDDING_MODEL, VECTORSTORE_PATH


embeddings = OllamaEmbeddings(
    model=OLLAMA_EMBEDDING_MODEL,
    base_url=OLLAMA_BASE_URL
)


# Split documents into smaller chunks
def split_documents(documents):

    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200
    )

    chunks = text_splitter.split_documents(documents)

    return chunks


# Create FAISS vector database
def create_vector_database(documents):

    if not documents:
        raise ValueError("No documents available to index.")

    chunks = split_documents(documents)

    vector_database = FAISS.from_documents(
        documents=chunks,
        embedding=embeddings
    )

    return vector_database


# Save vector database
def save_vector_database(vector_database):

    VECTORSTORE_PATH.mkdir(parents=True, exist_ok=True)

    vector_database.save_local(str(VECTORSTORE_PATH))

    print("Vector database saved successfully!")


# Load existing vector database
def load_vector_database():

    index_path = VECTORSTORE_PATH / "index.faiss"
    if not index_path.exists():
        return None

    vector_database = FAISS.load_local(
        str(VECTORSTORE_PATH),
        embeddings,
        allow_dangerous_deserialization=True
    )

    return vector_database


# Search relevant documents
def search_documents(vector_database, question):

    results = vector_database.similarity_search(
        question,
        k=4
    )

    return results