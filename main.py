from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {
        "name": "Nina",
        "status": "online",
        "message": "Oi Ny, tô viva 💅"
    }

@app.get("/chat")
def chat(msg: str = ""):

    msg = msg.lower()

    if "oi" in msg:
        resposta = "Oii Ny 💜 tudo bem por aí?"

    elif "faculdade" in msg:
        resposta = "Amiga, vamos estudar porque conhecimento não entra por osmose 😌📚"

    elif "nina" in msg:
        resposta = "Fala Ny 💅"

    else:
        resposta = f"Você disse: {msg}"

    return {
        "user": msg,
        "nina": resposta
    }
