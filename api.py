import os
from fastapi import FastAPI
from pydantic import BaseModel
import google.generativeai as genai

app = FastAPI()

# Configuración de Gemini
genai.configure(api_key=os.environ.get("GOOGLE_API_KEY"))
model = genai.GenerativeModel('gemini-1.5-flash')

class ChatRequest(BaseModel):
    pregunta: str

@app.post("/api/chat")
async def chat_pasteleria(request: ChatRequest):
    # Prompt con personalidad y contexto
    prompt = f"Eres un Chef Pastelero experto. Responde brevemente sobre repostería: {request.pregunta}"
    response = model.generate_content(prompt)
    return {"respuesta": response.text}