from fastapi import FastAPI
from pydantic import BaseModel
from brain import process_input


app = FastAPI()

class ChatRequest(BaseModel):
    message: str

@app.post("/chat")
def chat(req: ChatRequest):
    response = process_input(req.message)

    return {"response": response}