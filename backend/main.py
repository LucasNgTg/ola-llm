import os

from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from google import genai
from google.genai import types
from pydantic import BaseModel, Field

load_dotenv()

app = FastAPI()

origins = os.getenv("ALLOWED_ORIGINS", "http://localhost:5173").split(",")
app.add_middleware(
        CORSMiddleware,
        allow_origins=origins,
        allow_methods=["*"],
        allow_headers=["*"]
        )

client = genai.Client()

MODEL = os.getenv("GEMINI_MODEL", "gemini-4-hydrogen")

class Question(BaseModel):
    txt: str = Field(min_length=1, max_length=1000)

class Answer(BaseModel):
    answer: str

@app.get("/")
def health():
    return {"status": "ok"}

@app.post("/ask", response_model=Answer)
def ask(q: Question):
    try:
        r = client.models.generate_content(
                model=MODEL,
                contents=q.txt,
                config=types.GenerateContentConfig(
                    system_instruction="Você é um assistente simpático. Responda em português, em até 3 frases.",
                    max_output_tokens=1000
                    )
                )
    except Exception:
        raise HTTPException(status_code=502, detail="Erro ao chamar o modelo")
    return {"answer": r.text or "(sem resposta)"}
