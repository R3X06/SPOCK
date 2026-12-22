import httpx
from fastapi import FastAPI, Header, HTTPException
from pydantic import BaseModel
import os
from dotenv import load_dotenv

load_dotenv()                                  # reads .env into environment variables
API_KEYS = {}
for pair in os.getenv("API_KEYS", "").split(","):
    name, key = pair.split(":")
    API_KEYS[key] = name

OLLAMA_URL = "http://127.0.0.1:11434"

app = FastAPI() #create web app
class AskRequest(BaseModel):
    question: str


@app.get("/health") #decorator. It tells FastAPI: "when someone sends GET to /health, run the function below".
def health():
    try:
        httpx.get(f"{OLLAMA_URL}/api/version", timeout=3)
        ollama_ok = True             # we reached Ollama
    except httpx.ConnectError:
        ollama_ok = False            # we couldn't

    return {"status": "ok" if ollama_ok else "degraded", "ollama": ollama_ok} #dict turns into json

@app.post("/v1/ask")
def ask(body: AskRequest, x_api_key: str | None = Header(default=None)):
    if x_api_key not in API_KEYS:
        raise HTTPException(status_code=401, detail="Missing or invalid API key")
    ollama_body = {
        "model": "qwen2.5:3b-instruct-q4_K_M",
        "messages": [{"role": "user", "content": body.question}],
        "stream": False,
        "options": {"temperature": 0},
    }
    response = httpx.post(f"{OLLAMA_URL}/api/chat", json=ollama_body, timeout=300)
    data = response.json()
    return {"answer": data["message"]["content"]}
'''
uvicorn app.main:app --host 127.0.0.1 --port 8000 --reload
app.main:app means “in the file app/main.py, use the variable app”.
--host 127.0.0.1 means localhost only, the same safety rule as Ollama.
--reload restarts the server automatically when you save the file.
'''