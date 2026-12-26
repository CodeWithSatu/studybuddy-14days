# Day 6 – A Chatbot That Remembers

## What I Learned
- LLMs are stateless and do not remember previous messages automatically.
- Conversation history must be sent with every request to maintain context.
- Longer conversation history increases token usage.
- Trimming history helps manage context and token costs.
- System messages help define the chatbot's personality and behaviour.

## What I Built
Created `studybuddy/chat.py`, a chatbot that:
- Maintains conversation history.
- Uses a friendly StudyBuddy persona.
- Explains AI and ML concepts in simple language.
- Asks check-your-understanding questions.
- Retains the system message and last 4 conversation messages.

## Experiment
- Tested memory using full conversation history.
- Tested history trimming and observed that older information was forgotten.
- Verified the actual chat function with a simple AI explanation.

## Key Takeaway
A chatbot can maintain conversational context by receiving previous messages with every request, but trimming history means older details may no longer be available.