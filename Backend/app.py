from fastapi import FastAPI
from routes import chat, documents

app = FastAPI()

app.include_router(chat.router)
app.include_router(documents.router)

@app.get("/")
def home():
    return {"message": "AI Legal Assistant Running"}