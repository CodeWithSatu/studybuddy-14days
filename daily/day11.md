
# Day 11 - Building a RAG Chatbot with Sources

## Overview

On Day 11 of the 14 Days of AI Agents Challenge, I implemented Retrieval-Augmented Generation (RAG) in StudyBuddy.

RAG allows an AI assistant to retrieve relevant information from documents before generating an answer. This helps StudyBuddy answer questions using the available study materials instead of relying only on the model's general knowledge.

## What I Learned

- **Retrieval:** Finding relevant document chunks from the existing Chroma vector database.
- **Augmentation:** Adding the retrieved document content and source information to the prompt.
- **Generation:** Using the LLM to generate an answer based on the retrieved context.
- **Source Attribution:** Displaying the source file and page information associated with retrieved documents.
- **Grounded Responses:** Configuring StudyBuddy to respond with "I don't know from these notes." when the requested information is unavailable.

## Implementation

Created `studybuddy/rag.py` to build the RAG chain using:

- Existing document retriever from `studybuddy/kb.py`.
- `ChatPromptTemplate` to create the RAG prompt.
- `format_docs()` to include source and page metadata.
- `get_llm()` to generate answers.
- `enforce_fallback()` to standardise the response when information is unavailable.

Updated `app.py` to integrate the **Ask my notes** feature into the Streamlit application.

Users can now enter a question, retrieve relevant information from the study documents, receive an answer, and view the retrieved sources.

## Testing

Tested the RAG chain with five answerable questions and two unanswerable questions.

### Answerable Questions

1. What is artificial intelligence?
2. What is machine learning?
3. What are the three types of machine learning?
4. What is a dataset?
5. What is overfitting?

The chatbot generated answers using the retrieved study material.

### Unanswerable Questions

1. Who invented the telephone?
2. What is the population of Mars?

The chatbot returned:

"I don't know from these notes."

This demonstrated that the chatbot could handle questions whose answers were not available in the retrieved context.

## Streamlit Integration

Added the **Ask my notes** button to the StudyBuddy sidebar.

The feature:
- Accepts questions from the user.
- Searches the existing knowledge base.
- Generates context-based answers.
- Displays retrieved source files and page numbers.
- Maintains the conversation in the chat interface.

## Key Takeaway

Today, I learned how Retrieval-Augmented Generation connects document retrieval with LLM-based responses. I also understood the importance of grounding AI answers in relevant information and displaying sources to make responses more transparent.

StudyBuddy can now answer questions from study documents through its RAG-powered Ask my notes feature.
