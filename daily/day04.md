# Day 04 – Prompt Templates and First Chain 🔗

## 1. Prompt Templates
Prompt templates are reusable prompts with placeholders like `{topic}` and `{level}` that can be filled dynamically using code.

## 2. LCEL (LangChain Expression Language)
LCEL uses the pipe (`|`) operator to connect components such as prompts, models and output parsers into a chain.

## 3. Output Parser
`StrOutputParser` converts AI responses into plain text.

## 4. Workflows vs Agents
A workflow follows predefined steps designed by the developer, whereas an agent decides its own steps and actions based on the task.

## 5. Today's Implementation
Built two LangChain chains:

- **explain_chain:** Explains a topic according to the learner's level.
- **study_chain:** Converts the explanation into three short revision points.

## 6. Batch Processing
Used `.batch()` to generate revision points for three AI/ML topics:

- Tokens
- Temperature
- Context Window

## 7. Key Learning
Learned how to combine prompt templates, LLMs and output parsers to build a simple AI workflow using LCEL.