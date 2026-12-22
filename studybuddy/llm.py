import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()

def get_llm(temperature: float = 0.3):
    return ChatGroq(
        model="openai/gpt-oss-20b",
        temperature=temperature,
        max_tokens=1500,
        api_key=os.getenv("GROQ_API_KEY"),
    )