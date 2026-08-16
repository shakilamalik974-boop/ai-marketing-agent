from fastapi import FastAPI
from app.rag_pipeline import ask_question


app = FastAPI(
    title="AI Marketing Agent API"
)



@app.get("/")
def home():

    return {
        "message": "Marketing Agent Backend Running 🚀"
    }



@app.post("/ask")
def ask(data: dict):

    try:

        question = data["question"]

        answer = ask_question(question)


        return {
            "answer": answer
        }


    except Exception as e:

        print("ERROR:", e)

        return {
            "error": str(e)
        }