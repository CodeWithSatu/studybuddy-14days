# Day 03 – Comparing AI Models 🤖

## 1. Models Tested

- **Groq Large:** openai/gpt-oss-120b
- **Groq Small:** openai/gpt-oss-20b
- **Local Model:** llama3.2:3b (Ollama)

## 2. Model Comparison

| Prompt | Groq Large | Groq Small | Ollama Local |
|---|---:|---:|---:|
| Generative AI | 0.63 s | 0.84 s | 10.19 s |
| Machine Learning | 3.55 s | 2.24 s | 133.01 s |
| AI vs ML | 0.51 s | 0.68 s | 43.48 s |

## 3. Quality Scores

| Model | Score |
|---|---:|
| Groq Large | 5/5 |
| Groq Small | 4/5 |
| Ollama Local | 4/5 |

## 4. Key Observations

- Groq models generated responses much faster in this experiment.
- The larger Groq model provided detailed and structured explanations.
- The smaller Groq model also produced clear and relevant answers.
- Ollama successfully generated answers locally but took longer.

## 5. My Takeaway

Cloud models are useful when speed and response quality matter, while local models offer the advantage of running without sending prompts to a cloud model provider.

For StudyBuddy, I will initially use Groq for faster responses and keep Ollama as a local alternative.