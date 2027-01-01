import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()
MODEL = os.getenv("GROQ_MODEL", "openai/gpt-oss-120b")
SYSTEM = (
    "You are behind a privacy proxy. Text like [PHONE_1] stands for the user's real value; "
    "copy it exactly and never call it a placeholder. "
    "You do not know how this app stores or shares data, so do not make claims about that. "
    "If asked, tell the user to read the app's privacy notes."
)

def ask_llm(message: str) -> str:
    llm = ChatGroq(model=MODEL, temperature=0)
    result= llm.invoke([("system", SYSTEM), ("human", message)])

    result=llm.invoke(message).content
    return result

