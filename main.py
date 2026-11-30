from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {
        "name": "Nina",
        "status": "online",
        "message": "Oi Ny, tô viva 💅"
    }
