
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough

from studybuddy.llm import get_llm
from studybuddy.kb import get_retriever


# Get the existing retriever
retriever = get_retriever()


# RAG prompt
rag_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        "You are StudyBuddy, an AI learning assistant. "
        "Answer only from the context provided below. "
        "Do not use outside knowledge. "
        "If the answer is not available in the context, "
        "say exactly: I don't know from these notes. "
        "For every answer, mention the source file and page number "
        "using the metadata provided in the context.\n\n"
        "Context:\n{context}"
    ),
    ("human", "{question}")
])


# Format retrieved documents with source information
def format_docs(docs):
    return "\n\n".join(
        f"[Source: {d.metadata.get('source', 'Unknown')} | "
        f"Page: {d.metadata.get('page', 'N/A')}]\n"
        f"{d.page_content}"
        for d in docs
    )


# Standardize the fallback response
def enforce_fallback(answer):
    answer_lower = answer.lower()

    unavailable_phrases = [
        "don't have that information",
        "do not have that information",
        "not available in the context",
        "not provided in the context",
        "not mentioned in the context",
        "i don't know from these notes"
    ]

    if any(
        phrase in answer_lower
        for phrase in unavailable_phrases
    ):
        return "I don't know from these notes."

    return answer


# Build the RAG chain
rag_chain = (
    {
        "context": retriever | format_docs,
        "question": RunnablePassthrough()
    }
    | rag_prompt
    | get_llm()
    | StrOutputParser()
    | enforce_fallback
)
