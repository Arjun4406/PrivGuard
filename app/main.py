import os
import secrets
from collections import Counter

from fastapi import Depends, FastAPI, Header, HTTPException
from app.ratelimit import rate_limit
from pydantic import BaseModel, Field

from app.db import delete_user, get_user_records, init_db, save_record
from app.llm import ask_llm
from app.masker import mask, restore

app = FastAPI(title="DPDP Shield")
init_db()

KEEP = "Keep placeholders like [PHONE_1] exactly as written.\n\n"


def check_key(x_api_key: str = Header(default="")):
    expected = os.getenv("APP_API_KEY", "")
    if not expected or not secrets.compare_digest(x_api_key.encode(), expected.encode()):
        raise HTTPException(status_code=401, detail="Invalid API key")


class ChatRequest(BaseModel):
    user_id: str = Field(min_length=1, max_length=64)
    purpose: str = Field(min_length=3, max_length=100)
    consent: bool
    message: str = Field(min_length=1, max_length=4000)


class ChatResponse(BaseModel):
    reply: str
    masked_message: str
    masked_counts: dict[str, int]


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/chat", response_model=ChatResponse, dependencies=[Depends(rate_limit), Depends(check_key)])
def chat(request: ChatRequest):
    if not request.consent:
        raise HTTPException(status_code=403, detail="Consent required")

    masked, mapping = mask(request.message)
    save_record(request.user_id, request.purpose, mapping)
    try:
        reply = ask_llm(KEEP + masked)
    except Exception as error:
        print("LLM error:", type(error).__name__)
        raise HTTPException(status_code=502, detail="LLM call failed")

    counts = Counter(key[1:].rsplit("_", 1)[0] for key in mapping)
    return ChatResponse(reply=restore(reply, mapping), masked_message=masked, masked_counts=counts)


@app.get("/users/{user_id}", dependencies=[Depends(check_key)])
def my_data(user_id: str):
    return {"records": get_user_records(user_id)}


@app.delete("/users/{user_id}", dependencies=[Depends(check_key)])
def erase(user_id: str):
    return {"deleted_records": delete_user(user_id)}
