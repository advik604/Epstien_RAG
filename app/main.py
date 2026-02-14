from fastapi import FastAPI
from app.rag_pipeline import ask_question

app = FastAPI()

@app.post("/query")
def query(data: dict):
    question = data["question"]
    return ask_question(question)
