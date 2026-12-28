
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableLambda

from studybuddy.llm import get_llm
from studybuddy.schemas import FlashcardSet, QuizSet


# Initialize the language model
llm = get_llm()


# Step 1: Explain a topic based on the learner's level
explain_prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful AI tutor. Explain topics to a {level} learner in simple language, using fewer than 120 words."),
    ("human", "Explain {topic}."),
])

explain_chain = explain_prompt | llm | StrOutputParser()


# Step 2: Convert the explanation into three revision points
points_prompt = ChatPromptTemplate.from_template(
    "Convert the following explanation into exactly 3 short and clear revision bullet points:\n\n{text}"
)

study_chain = (
    explain_chain
    | RunnableLambda(lambda text: {"text": text})
    | points_prompt
    | llm
    | StrOutputParser()
)


# Step 3: Generate five structured flashcards
def make_flashcards(topic):
    card_maker = llm.with_structured_output(FlashcardSet)

    result = card_maker.invoke(
        f"Create exactly 5 beginner-friendly flashcards about {topic}. "
        "Keep questions short and answers clear and accurate."
    )

    return result


# Step 4: Generate three structured quiz questions
def make_quiz(topic):
    quiz_maker = llm.with_structured_output(QuizSet)

    result = quiz_maker.invoke(
        f"Create exactly 3 beginner-friendly multiple-choice questions "
        f"about {topic}. Each question must have exactly 4 options. "
        "Set correct_index to the zero-based index of the correct option "
        "(0, 1, 2, or 3). Ensure the correct answers are factually accurate."
    )

    # Validate correct answer indexes
    for question in result.questions:
        if not 0 <= question.correct_index <= 3:
            raise ValueError("Invalid correct answer index!")

    return result
# Step 5: Summarise uploaded study notes
summarise_prompt = ChatPromptTemplate.from_template(
    """
    You are a helpful AI tutor.
    Summarise the following study material in simple language.
    Include the most important concepts as clear bullet points.

    Study material:
    {text}
    """
)

summarise_chain = summarise_prompt | llm | StrOutputParser()
