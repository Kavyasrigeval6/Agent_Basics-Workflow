from fastapi import FastAPI
from pydantic import BaseModel
from Rag_App import get_data
app=FastAPI()
class Input(BaseModel):
    question:str
@app.post("/app")
def get_input(input:Input):
    output=get_data(input.question)
    return output