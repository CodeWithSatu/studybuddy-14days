# Day 05 – Structured Output: Flashcards and Quizzes 🤖

## 1. What Is Structured Output?
Structured output makes LLM responses follow a predefined format, such as JSON or a Pydantic model, instead of returning plain text.

## 2. Pydantic
Pydantic validates data using Python models and ensures that the output follows the expected structure and data types.

## 3. LangChain `with_structured_output()`
This method helps an LLM generate responses that match a specified Pydantic schema.

## 4. What I Built
- Created `Flashcard` and `FlashcardSet` models.
- Generated 5 flashcards about Artificial Intelligence and Machine Learning.
- Created `QuizQuestion` and `QuizSet` models.
- Generated 3 multiple-choice questions with 4 options each.
- Added answer validation and a terminal-based quiz with score tracking.

## 5. Quiz Result
**Score: 2/3**

## 6. Key Learning
Structured output makes AI responses more consistent and easier to validate. However, schema validation does not guarantee factual accuracy, so generated answers should still be checked.