
import streamlit as st

from studybuddy.chat import chat
from studybuddy.chains import study_chain, make_flashcards


# Page configuration
st.set_page_config(
    page_title="StudyBuddy",
    page_icon="🤖",
    layout="wide"
)

# App heading
st.title("🤖 StudyBuddy")
st.markdown(
    "### Learn, interact, and revise — all with your AI study companion."
)


# Initialize session state
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

if "flashcards" not in st.session_state:
    st.session_state.flashcards = None

if "explanation" not in st.session_state:
    st.session_state.explanation = None


# Sidebar
with st.sidebar:
    st.header("📚 Study Tools")

    topic = st.text_input(
        "Enter a topic",
        placeholder="e.g. Machine Learning"
    )

    explain_button = st.button(
        "Explain",
        use_container_width=True
    )

    flashcard_button = st.button(
        "Flashcards",
        use_container_width=True
    )

    st.divider()

    st.subheader("About StudyBuddy")
    st.write(
        "Learn concepts, revise important points "
        "and generate flashcards."
    )

    if st.button("Clear Study Session", use_container_width=True):
        st.session_state.chat_history = []
        st.session_state.explanation = None
        st.session_state.flashcards = None
        st.rerun()


# Explain topic
if explain_button:
    if topic.strip():
        with st.spinner("Preparing your explanation..."):
            try:
                result = study_chain.invoke({
                    "topic": topic.strip(),
                    "level": "beginner"
                })

                st.session_state.explanation = result

            except Exception as e:
                st.error(f"Could not generate explanation: {e}")
    else:
        st.warning("Please enter a topic first.")


# Generate flashcards
if flashcard_button:
    if topic.strip():
        with st.spinner("Generating your flashcards..."):
            try:
                result = make_flashcards(topic.strip())
                st.session_state.flashcards = result

            except Exception as e:
                st.error(f"Could not generate flashcards: {e}")
    else:
        st.warning("Please enter a topic first.")


# Display explanation
if st.session_state.explanation:
    st.subheader("📖 Topic Explanation")
    st.write(st.session_state.explanation)


# Chat section
st.divider()
st.subheader("💬 Chat with StudyBuddy")
st.write(
    "Ask anything about Artificial Intelligence and Machine Learning."
)


# Display chat history
for message in st.session_state.chat_history:
    if message.type == "human":
        with st.chat_message("user"):
            st.write(message.content)

    elif message.type == "ai":
        with st.chat_message("assistant"):
            st.write(message.content)


# Chat input
if prompt := st.chat_input("Ask me anything you are studying..."):
    try:
        reply, updated_history = chat(
            st.session_state.chat_history,
            prompt
        )

        st.session_state.chat_history = updated_history
        st.rerun()

    except Exception as e:
        st.error(f"Something went wrong: {e}")


# Flashcards section - displayed below chat
if st.session_state.flashcards is not None:
    st.divider()

    st.subheader(
        f"🗂️ Flashcards: {st.session_state.flashcards.topic}"
    )

    for index, card in enumerate(
        st.session_state.flashcards.cards,
        start=1
    ):
        with st.expander(
            f"Flashcard {index}: {card.question}"
        ):
            st.write(f"**Answer:** {card.answer}")
