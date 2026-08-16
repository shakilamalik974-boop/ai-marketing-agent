from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceEmbeddings


def test_search():

    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    db = FAISS.load_local(
        "db",
        embeddings,
        allow_dangerous_deserialization=True
    )


    question = "What is RAG?"

    results = db.similarity_search(question, k=2)


    print("Question:")
    print(question)

    print("\nRelevant Documents:\n")


    for result in results:
        print("--------------------")
        print(result.page_content)


if __name__ == "__main__":
    test_search()