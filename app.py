
import streamlit as st

from langchain_core.messages import HumanMessage, AIMessage

from studybuddy.chat import chat
from studybuddy.chains import (
    study_chain,
    make_flashcards,
    summarise_chain
)
from studybuddy.loaders import load_all
from studybuddy.rag import rag_chain, retriever


# Page configuration
st.set_page_config(
    page_title="StudyBuddy",
    page_icon="🤖",
    layout="wide"
)


# App heading
st.title("🤖 StudyBuddy")
st.markdown(
    "### Your AI-powered learning companion for Artificial Intelligence and Machine Learning."
)


# Initialize session state
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

if "display_history" not in st.session_state:
    st.session_state.display_history = []

    # Preserve existing conversation when updating the app
    for message in st.session_state.chat_history:
        if message.type in ["human", "ai"]:
            st.session_state.display_history.append({
                "role": message.type,
                "content": message.content,
                "kind": "text"
            })


# Sidebar
with st.sidebar:
    st.header("📚 Study Tools")

    topic = st.text_input(
        "Enter a topic or question",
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

    summarise_button = st.button(
        "Summarise my notes",
        use_container_width=True
    )

    ask_notes_button = st.button(
        "Ask my notes",
        use_container_width=True
    )

    st.divider()

    st.subheader("About StudyBuddy")
    st.write(
        "Learn concepts, chat with your AI tutor, "
        "generate flashcards, summarise your study notes "
        "and ask questions from your documents."
    )

    if st.button(
        "Clear Study Session",
        use_container_width=True
    ):
        st.session_state.chat_history = []
        st.session_state.display_history = []
        st.rerun()


# Explain topic
if explain_button:
    if topic.strip():
        user_message = f"Explain {topic.strip()}."

        with st.spinner("Preparing your explanation..."):
            try:
                result = study_chain.invoke({
                    "topic": topic.strip(),
                    "level": "beginner"
                })

                st.session_state.chat_history.extend([
                    HumanMessage(content=user_message),
                    AIMessage(content=result)
                ])

                st.session_state.display_history.extend([
                    {
                        "role": "human",
                        "content": user_message,
                        "kind": "text"
                    },
                    {
                        "role": "ai",
                        "content": result,
                        "kind": "text"
                    }
                ])

            except Exception as e:
                st.error(f"Could not generate explanation: {e}")

    else:
        st.warning("Please enter a topic first.")


# Generate flashcards
if flashcard_button:
    if topic.strip():
        user_message = f"Generate flashcards on {topic.strip()}."

        with st.spinner("Generating your flashcards..."):
            try:
                result = make_flashcards(topic.strip())

                flashcard_text = (
                    f"I have generated {len(result.cards)} flashcards "
                    f"about {topic.strip()}."
                )

                st.session_state.chat_history.extend([
                    HumanMessage(content=user_message),
                    AIMessage(content=flashcard_text)
                ])

                st.session_state.display_history.extend([
                    {
                        "role": "human",
                        "content": user_message,
                        "kind": "text"
                    },
                    {
                        "role": "ai",
                        "content": result,
                        "kind": "flashcards"
                    }
                ])

            except Exception as e:
                st.error(f"Could not generate flashcards: {e}")

    else:
        st.warning("Please enter a topic first.")


# Summarise study notes
if summarise_button:
    user_message = "Summarise my notes."

    with st.spinner("Loading and summarising your notes..."):
        try:
            documents = load_all("data")

            if documents:
                combined_text = "\n\n".join(
                    doc.page_content for doc in documents
                )

                result = summarise_chain.invoke({
                    "text": combined_text[:12000]
                })

                st.session_state.chat_history.extend([
                    HumanMessage(content=user_message),
                    AIMessage(content=result)
                ])

                st.session_state.display_history.extend([
                    {
                        "role": "human",
                        "content": user_message,
                        "kind": "text"
                    },
                    {
                        "role": "ai",
                        "content": result,
                        "kind": "text"
                    }
                ])

            else:
                st.warning(
                    "No PDF or text files found in the data folder."
                )

        except Exception as e:
            st.error(f"Could not summarise notes: {e}")


# Ask my notes using RAG
if ask_notes_button:

    if topic.strip():
        question = topic.strip()

        with st.spinner(
            "Searching your notes and preparing an answer..."
        ):
            try:
                # Retrieve relevant document chunks
                documents = retriever.invoke(question)

                # Generate answer using RAG
                answer = rag_chain.invoke(question)

                # Collect unique source information
                sources = []
                seen_sources = set()

                for doc in documents:
                    source = doc.metadata.get("source", "Unknown")
                    page = doc.metadata.get("page", "N/A")

                    source_key = (source, page)

                    if source_key not in seen_sources:
                        seen_sources.add(source_key)

                        sources.append({
                            "source": source,
                            "page": page
                        })

                # Update conversation history
                st.session_state.chat_history.extend([
                    HumanMessage(content=question),
                    AIMessage(content=answer)
                ])

                st.session_state.display_history.extend([
                    {
                        "role": "human",
                        "content": question,
                        "kind": "text"
                    },
                    {
                        "role": "ai",
                        "content": answer,
                        "kind": "rag",
                        "sources": sources
                    }
                ])

            except Exception as e:
                st.error(
                    f"Could not answer from your notes: {e}"
                )

    else:
        st.warning(
            "Please enter a question in the topic box first."
        )


# Chat section
st.divider()
st.subheader("💬 Chat with StudyBuddy")
st.write(
    "Ask questions or use the study tools in the sidebar."
)


# Display conversation history
for message in st.session_state.display_history:

    if message["role"] == "human":

        with st.chat_message("user"):
            st.write(message["content"])

    elif message["role"] == "ai":

        with st.chat_message("assistant"):

            if message["kind"] == "flashcards":

                result = message["content"]

                st.write(
                    f"Here are your {len(result.cards)} flashcards "
                    f"on **{result.topic}**:"
                )

                for index, card in enumerate(
                    result.cards,
                    start=1
                ):
                    with st.expander(
                        f"Flashcard {index}: {card.question}"
                    ):
                        st.write(f"**Answer:** {card.answer}")

            elif message["kind"] == "rag":

                st.write(message["content"])

                with st.expander("📚 View sources"):

                    for source in message["sources"]:

                        st.write(
                            f"**File:** {source['source']}"
                        )

                        st.write(
                            f"**Page:** {source['page']}"
                        )

                        st.divider()

            else:
                st.write(message["content"])


# Chat input
if prompt := st.chat_input(
    "Ask me anything you are studying..."
):

    try:
        reply, updated_history = chat(
            st.session_state.chat_history,
            prompt
        )

        st.session_state.chat_history = updated_history

        st.session_state.display_history.extend([
            {
                "role": "human",
                "content": prompt,
                "kind": "text"
            },
            {
                "role": "ai",
                "content": reply,
                "kind": "text"
            }
        ])

        st.rerun()

    except Exception as e:
        st.error(f"Something went wrong: {e}")
