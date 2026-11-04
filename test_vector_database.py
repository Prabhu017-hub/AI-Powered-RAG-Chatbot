from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

from langchain_core.documents import Document

from vector_database import (
    create_vector_database,
    save_vector_database,
    search_documents
)


def main():
    documents = [
        Document(
            page_content="Artificial Intelligence enables machines "
            "to perform tasks that normally require human intelligence."
        ),
        Document(
            page_content="Machine Learning is a branch of AI "
            "that learns patterns from data."
        ),
        Document(
            page_content="Deep Learning uses neural networks "
            "to learn complex patterns."
        )
    ]

    print("Creating FAISS vector database...")
    db = create_vector_database(documents)

    with TemporaryDirectory() as temp_dir:
        with patch("vector_database.VECTORSTORE_PATH", Path(temp_dir)):
            save_vector_database(db)

    question = "What is Machine Learning?"
    results = search_documents(db, question)

    print("\nRelevant search results:\n")
    for result in results:
        print(result.page_content)
        print("--------------------")

    print("\nFAISS test completed successfully!")


if __name__ == "__main__":
    main()