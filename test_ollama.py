from langchain_ollama import ChatOllama

llm = ChatOllama(
    model="llama3.2:3b",
    temperature=0.3
)

response = llm.invoke(
    "What is Generative AI? Explain in 2 simple lines."
)

print(response.content)