
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableLambda

from studybuddy.llm import get_llm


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
