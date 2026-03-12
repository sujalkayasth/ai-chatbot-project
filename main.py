from fastapi import FastAPI
from fastapi.responses import FileResponse
from pydantic import BaseModel

import chart
import chatbot


app = FastAPI()


class Message(BaseModel):

    text: str



@app.get("/")
def home():

    return {"message": "AI Chatbot Running"}



@app.post("/chat")
def chat(message: Message):

    response = chatbot.chatbot_response(message.text)


    if response == "chart":

        file = chart.create_chart()

        return FileResponse(file, media_type="image/png")


    return {"response": response}