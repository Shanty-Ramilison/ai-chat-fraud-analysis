from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, field_validator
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

sessions = {}

class Question(BaseModel):
    question: str
    session_id: str

    # Validation 1 : rejette les questions vides ou juste des espaces
    @field_validator("question")
    @classmethod
    def question_non_vide(cls, valeur):
        if not valeur.strip():
            raise ValueError("La question ne peut pas être vide")
        # Validation 2 : limite la longueur pour éviter l'abus/coût excessif
        if len(valeur) > 1000:
            raise ValueError("Question trop longue (max 1000 caractères)")
        return valeur

@app.post("/chat")
def chat(payload: Question):
    if payload.session_id not in sessions:
        sessions[payload.session_id] = [
            {
                "role": "system",
                "content": f"Tu es un assistant qui repond aux questions UNIQUEMENT a partir du document suivant.\n\nDOCUMENT:\n{contenu_document}"
            }
        ]
    
    sessions[payload.session_id].append({"role": "user", "content": payload.question})
    
    # Validation 3 : si Groq plante (API down, quota dépassé...), 
    # on capture l'erreur au lieu de laisser le serveur crasher
    try:
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=sessions[payload.session_id],
            temperature=0.3,
            max_tokens=500
        )
        reponse_ia = response.choices[0].message.content
    except Exception as e:
        # On retire la question ratée de l'historique pour ne pas le corrompre
        sessions[payload.session_id].pop()
        raise HTTPException(status_code=503, detail="Le service IA est temporairement indisponible. Réessaie dans quelques instants.")
    
    sessions[payload.session_id].append({"role": "assistant", "content": reponse_ia})
    
    return {"reponse": reponse_ia}