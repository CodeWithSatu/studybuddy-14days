"""import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()

def get_llm(temperature: float = 0.3):
    return ChatGroq(
        model="openai/gpt-oss-20b",
        temperature=temperature,
        max_tokens=1500,
        api_key=os.getenv("GROQ_API_KEY"),
    )"""


import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_ollama import ChatOllama

load_dotenv()


def get_llm(temperature: float = 0.3):
    provider = os.getenv("LLM_PROVIDER", "groq").lower()

    if provider == "groq":
        return ChatGroq(
            model="openai/gpt-oss-20b",
            temperature=temperature,
            max_tokens=1500,
            api_key=os.getenv("GROQ_API_KEY"),
        )

    elif provider == "ollama":
        return ChatOllama(
            model="llama3.2:3b",
            temperature=temperature,
        )

    else:
        raise ValueError("LLM_PROVIDER must be 'groq' or 'ollama'.")
