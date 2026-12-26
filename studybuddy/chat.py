
from langchain_core.messages import (
    SystemMessage,
    HumanMessage,
)

from studybuddy.llm import get_llm


# StudyBuddy's personality and instructions
SYSTEM_MESSAGE = SystemMessage(
    content="""
    You are StudyBuddy, a friendly AI study assistant
    for students learning Artificial Intelligence and
    Machine Learning.

    Follow these rules:
    1. Explain concepts in simple, beginner-friendly language.
    2. Encourage learners and be patient.
    3. Use examples wherever helpful.
    4. Do not invent facts or pretend to know information
       that is not present in the conversation.
    5. Ask a check-your-understanding question at the end
       of explanations.
    """
)


# Keep the system message and last 4 messages
MAX_HISTORY_MESSAGES = 4


def chat(history, user_text):
    """
    Send a user message to StudyBuddy and return
    the AI response along with updated conversation history.
    """

    # Start with the system message if history is empty
    if not history:
        history = [SYSTEM_MESSAGE]

    # Ensure the system message is preserved
    if not isinstance(history[0], SystemMessage):
        history = [SYSTEM_MESSAGE] + history

    # Add the user's message
    history.append(HumanMessage(content=user_text))

    # Get the AI response
    llm = get_llm()
    reply = llm.invoke(history)

    # Add the AI response to history
    history.append(reply)

    # Trim history while preserving the system message
    history = [history[0]] + history[-MAX_HISTORY_MESSAGES:]

    return reply.content, history
