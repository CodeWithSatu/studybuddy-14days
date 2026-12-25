
from pydantic import BaseModel, Field


class Flashcard(BaseModel):
    question: str = Field(description="A short question about the topic")
    answer: str = Field(description="A clear one-line answer")


class FlashcardSet(BaseModel):
    topic: str = Field(description="The topic of the flashcards")
    cards: list[Flashcard] = Field(
        description="Exactly five beginner-friendly flashcards",
        min_length=5,
        max_length=5
    )


class QuizQuestion(BaseModel):
    question: str = Field(description="A beginner-friendly quiz question")
    options: list[str] = Field(
        description="Exactly four answer options",
        min_length=4,
        max_length=4
    )
    correct_index: int = Field(
        description="Zero-based index of the correct option (0 to 3)",
        ge=0,
        le=3
    )


class QuizSet(BaseModel):
    topic: str = Field(description="The topic of the quiz")
    questions: list[QuizQuestion] = Field(
        description="Exactly three multiple-choice questions",
        min_length=3,
        max_length=3
    )
