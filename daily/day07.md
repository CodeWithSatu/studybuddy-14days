# Day 7 – Building the StudyBuddy Streamlit App

## Objective

Build a simple, interactive web application for StudyBuddy using Streamlit, bringing together the LLM chains, structured flashcards and conversation memory developed in the previous days.

## What I Built

Created a Streamlit-based AI learning assistant for Artificial Intelligence and Machine Learning.

### Features Implemented

- **Interactive Chat:** Chat with StudyBuddy using the friendly AI tutor persona.
- **Conversation Memory:** Maintain recent conversation history during the session.
- **Topic Explanation:** Generate beginner-friendly explanations and three revision points using the existing study chain.
- **Flashcard Generation:** Generate five structured flashcards for a given topic.
- **Expandable Flashcards:** Display questions and reveal their answers using Streamlit expanders.
- **Sidebar:** Added topic input and separate Explain and Flashcards buttons.
- **Session Management:** Added a Clear Study Session button to reset the chat, explanation and flashcards.

## Technologies Used

- Python
- Streamlit
- LangChain
- Groq API
- Pydantic
- Python-dotenv

## Implementation

1. Installed Streamlit and updated `requirements.txt`.
2. Created `app.py` in the project root.
3. Integrated the existing `chat()` function from `studybuddy/chat.py`.
4. Connected `study_chain` for topic explanations.
5. Connected `make_flashcards()` for structured flashcard generation.
6. Used Streamlit session state to maintain chat history and generated results.
7. Tested the application locally using:

```bash
streamlit run app.py
```

## Challenges Faced

- Flashcards were successfully generated but initially did not appear as expected in the application.
- Used debugging output to confirm that the flashcard-generation function was returning all five cards.
- Adjusted the display logic and session-state handling to show flashcards correctly.
- Ensured that old flashcards could be cleared using the Clear Study Session button.

## Outcome

Successfully built and tested **StudyBuddy v0.1**, an interactive AI-powered learning assistant that combines conversation, topic explanations and flashcard generation in one Streamlit application.

## Key Learnings

- Building interactive interfaces with Streamlit.
- Managing application state using `st.session_state`.
- Integrating existing LangChain components into a web application.
- Displaying structured LLM outputs in a user-friendly interface.
- Debugging and handling application reruns in Streamlit.

## Project Files

- `app.py` – Main Streamlit application.
- `studybuddy/chat.py` – Chat functionality and conversation memory.
- `studybuddy/chains.py` – Explanation and flashcard-generation chains.
- `studybuddy/schemas.py` – Structured output schemas.
- `requirements.txt` – Project dependencies.
- `screenshots/studybuddy-v0.1.png` – Application screenshot.

**Day 7 completed!**