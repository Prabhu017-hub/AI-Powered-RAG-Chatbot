from rag_pipeline import ask_question


def main():
    print("Testing RAG Pipeline...")

    question = "What is Machine Learning?"
    answer, sources = ask_question(question)

    print("\nQuestion:")
    print(question)

    print("\nAI Answer:")
    print(answer)

    print("\nSources:")
    for source in sources:
        print(source)

    print("\nRAG Pipeline Test Completed!")


if __name__ == "__main__":
    main()