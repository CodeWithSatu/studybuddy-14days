import time
from langchain_groq import ChatGroq
from langchain_ollama import ChatOllama
from dotenv import load_dotenv

load_dotenv()

models = {
    "Groq Large": ChatGroq(
        model="openai/gpt-oss-120b",
        temperature=0
    ),
    "Groq Small": ChatGroq(
        model="openai/gpt-oss-20b",
        temperature=0
    ),
    "Ollama Local": ChatOllama(
        model="llama3.2:3b",
        temperature=0
    )
}

prompts = [
    "What is Generative AI? Explain in 2 lines.",
    "Explain Machine Learning using a real-life example.",
    "What is the difference between AI and ML? Keep it simple."
]

for prompt in prompts:
    print("\n" + "=" * 70)
    print("PROMPT:", prompt)
    print("=" * 70)

    for name, model in models.items():
        start = time.time()

        try:
            response = model.invoke(prompt)
            elapsed = time.time() - start

            print(f"\n{name} | Time: {elapsed:.2f} seconds")
            print(response.content)

        except Exception as e:
            print(f"\n{name} | ERROR: {e}")