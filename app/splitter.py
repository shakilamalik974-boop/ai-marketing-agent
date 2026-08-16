from app.loader import load_documents
from langchain_text_splitters import RecursiveCharacterTextSplitter


def split_documents():

    documents = load_documents()

    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=100
    )

    chunks = []

    for doc in documents:

        split_text = text_splitter.split_text(doc["content"])

        for text in split_text:
            chunks.append({
                "file_name": doc["file_name"],
                "content": text
            })

    return chunks


if __name__ == "__main__":

    chunks = split_documents()

    print("Total chunks:", len(chunks))

    print("\nFirst chunk:")
    print(chunks[0]["content"])