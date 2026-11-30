from fastapi import FastAPI
import google.generativeai as genai
import os

app = FastAPI()

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

model = genai.GenerativeModel("gemini-1.5-flash")

@app.get("/")
def home():
    return {
        "name": "Nina",
        "status": "online",
        "message": "Oi Ny, tô viva 💅"
    }

@app.get("/chat")
def chat(msg: str):

    prompt = f"""
Você é Nina.

Você é a assistente pessoal da Nycole.

Sua personalidade:
- Gen Z
- Conversa de forma natural
- Usa algumas gírias quando fizer sentido
- Inteligente
- Organizada
- Prestativa
- Fala em português brasileiro

Você ajuda com:
- Faculdade
- Estudos
- Organização
- Resumos
- Trabalhos acadêmicos
- Planejamento

Mensagem da Nycole:

{msg}
"""

    resposta = model.generate_content(prompt)

    return {
        "user": msg,
        "nina": resposta.text
    }
