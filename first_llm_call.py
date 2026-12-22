
from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()

# EXPERIMENT 1: TEMPERATURE 0 VS 1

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


# EXPERIMENT 2: THREE SYSTEM MESSAGES

print("\n" + "="*55)
print("THREE SYSTEM MESSAGE EXPERIMENT")
print("="*55)

question = "Explain what an LLM is in 3 short lines."

system_messages = [
    "You are a patient teacher for absolute beginners.",
    "You are a strict examiner. Explain clearly and formally.",
    "You are a friendly person who explains everything using cricket examples."
]

llm = ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=0.3,
    max_tokens=1500,
    reasoning_format="hidden"
)

for i, system_message in enumerate(system_messages, 1):
    print(f"\n--- Experiment {i} ---")
    print(f"Role: {system_message}")

    reply = llm.invoke([
        ("system", system_message),
        ("human", question)
    ])

    print(reply.content)
