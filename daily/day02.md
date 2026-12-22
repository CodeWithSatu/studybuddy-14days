# Day 02 – First LLM Call 🚀

**Date:** 22 December 2026

## 1. Setup
- Created a Python virtual environment using `venv`.
- Installed LangChain, LangChain-Groq and python-dotenv.
- Configured the Groq API key using `.env`.
- Used the `openai/gpt-oss-20b` model.

## 2. First LLM Call
Successfully connected to the Groq API and generated a response using LangChain.

## 3. System Message Experiment
Tested the same question with three different roles:
- **Patient Teacher:** Simple and beginner-friendly explanation.
- **Strict Examiner:** Formal and technical explanation.
- **Cricket Friend:** Explained LLMs using cricket analogies.

**Observation:** System messages influence the model's tone, vocabulary and explanation style.

## 4. Temperature Experiment

- **Temperature 0:** Produced a focused explanation using a cosmic librarian analogy.
- **Temperature 1:** Produced a more creative explanation using a master story-chef analogy.

**Observation:** Higher temperature can produce more varied and creative responses.

## 5. Key Takeaways
- Made my first successful LLM API call.
- Learned to use system and human messages.
- Explored how system prompts and temperature affect responses.
- Created a reusable LLM configuration using `get_llm()`.