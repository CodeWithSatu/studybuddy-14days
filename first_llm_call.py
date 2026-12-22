
from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()

llm = ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=0,
    max_tokens=1500
)

reply = llm.invoke([
    ("system", "You are a friendly teacher."),
    ("human", "Explain what an LLM is using a creative analogy in 3 short lines.")
])

print("Response:", repr(reply.content))
print("Finish reason:", reply.response_metadata.get("finish_reason"))
