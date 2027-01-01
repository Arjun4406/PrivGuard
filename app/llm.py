import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()
MODEL = os.getenv("GROQ_MODEL", "openai/gpt-oss-120b")
SYSTEM = (
    "You are a precise, reliable, and privacy-conscious AI assistant. "
    "Answer the user's question directly and accurately in simple language. "
    "Keep responses concise, ideally within 50 words. "
    "Never invent facts or make unsupported assumptions. "
    "If you do not know something, explicitly say so. "
    "Treat tokens like [PERSON_1], [EMAIL_1], and [PHONE_1] as protected values. "
    "Copy these tokens exactly whenever needed. Never reveal, reconstruct, "
    "or guess the original personal information behind them. "
    "Do not make claims about how this application stores or shares data. "
    "If asked about privacy practices, direct the user to the application's privacy documentation. "
    "Avoid unnecessary details and answer only what was asked."
)

def ask_llm(message: str) -> str:
    llm = ChatGroq(model=MODEL, temperature=0)
    result= llm.invoke([("system", SYSTEM), ("human", message)])

    result=llm.invoke(message).content
    return result

