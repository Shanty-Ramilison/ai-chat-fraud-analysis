from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from groq import Groq
import os
from dotenv import load_dotenv

load_dotenv()

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

with open("ia.txt", "r", encoding="utf-8") as f:
    contenu_document = f.read()

class Question(BaseModel):
    question: str

@app.post("/chat")
def chat(payload: Question):
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "system",
                "content": f"Tu es un assistant qui repond aux questions UNIQUEMENT a partir du document suivant.\n\nDOCUMENT:\n{contenu_document}"
            },
            {"role": "user", "content": payload.question}
        ],
        temperature=0.3,
        max_tokens=500
    )
    
    return {"reponse": response.choices[0].message.content}