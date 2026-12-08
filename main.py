from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="API Crittografia Didattica")

class CipherRequest(BaseModel):
    text: str
    shift: int

@app.get("/")
def health_check():
    return {"status": "online", "docs": "/docs"}

@app.post("/caesar/encrypt")
def caesar_encrypt(req: CipherRequest):
    result = []
    for ch in req.text:
        if "a" <= ch <= "z":
            result.append(chr((ord(ch) - ord("a") + req.shift) % 26 + ord("a")))
        elif "A" <= ch <= "Z":
            result.append(chr((ord(ch) - ord("A") + req.shift) % 26 + ord("A")))
        else:
            result.append(ch)
    return {"ciphertext": "".join(result)}