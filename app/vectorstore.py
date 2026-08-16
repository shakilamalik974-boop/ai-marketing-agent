from app.splitter import split_documents
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from dotenv import load_dotenv


load_dotenv()


def create_vectorstore():

    chunks = split_documents()


    texts = []
    metadatas = []


    for chunk in chunks:

        texts.append(
            chunk["content"]
        )

        metadatas.append(
            {
                "source": chunk["file_name"]
            }
        )



    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )



    vectorstore = FAISS.from_texts(
        texts=texts,
        embedding=embeddings,
        metadatas=metadatas
    )



    vectorstore.save_local("db")


    print("Vector database created successfully!")



if __name__ == "__main__":

    create_vectorstore()