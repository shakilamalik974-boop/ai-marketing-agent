import os
from pypdf import PdfReader


DOCS_PATH = "data/docs"


def load_documents():

    documents = []


    for file_name in os.listdir(DOCS_PATH):


        file_path = os.path.join(
            DOCS_PATH,
            file_name
        )


        # TXT files

        if file_name.endswith(".txt"):


            with open(
                file_path,
                "r",
                encoding="utf-8"
            ) as file:


                text = file.read()


                documents.append(
                    {
                        "file_name": file_name,
                        "content": text
                    }
                )


        # PDF files

        elif file_name.endswith(".pdf"):


            reader = PdfReader(file_path)


            text = ""


            for page in reader.pages:

                text += page.extract_text() or ""


            documents.append(
                {
                    "file_name": file_name,
                    "content": text
                }
            )



    return documents



if __name__ == "__main__":


    docs = load_documents()


    for doc in docs:

        print("\n" + "=" * 50)
        print(f"FILE: {doc['file_name']}")
        print("=" * 50)

        print(doc["content"][:1000])