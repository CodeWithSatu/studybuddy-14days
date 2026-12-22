
from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()

question = "Explain what an LLM is using a creative analogy."

for temp in [0, 1]:
    llm = ChatGroq(
        model="openai/gpt-oss-20b",
        temperature=temp,
        max_tokens=3000,
        reasoning_format="hidden"
    )

    print(f"\n{'='*55}")
    print(f"TEMPERATURE: {temp}")
    print("="*55)

    reply = llm.invoke([
        ("system", "You are a friendly teacher. Answer in exactly 3 short lines."),
        ("human", question)
    ])

    print(reply.content)
    print("Finish reason:", reply.response_metadata.get("finish_reason"))
