from collections.abc import Iterator

from langchain_core.prompts import ChatPromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI
from sqlalchemy.orm import Session

from app.ai.prompts import SYSTEM_PROMPT
from app.schemas.ask import ChatResponse
from app.services.knowledge import get_context


def answer(db: Session, question: str, llm: ChatGoogleGenerativeAI) -> ChatResponse:
    context = get_context(db, question)

    if not context:
        return ChatResponse(
            answer="The knowledge base does not contain information to answer this question.",
            source_ids=[],
            needs_human_support=True,
        )

    prompt = ChatPromptTemplate.from_messages([
        ("system", SYSTEM_PROMPT),
        ("human", "Context: {context}. Question: {question}")
    ])

    llm = llm.with_structured_output(ChatResponse)

    chain = prompt | llm
    return chain.invoke({"context": context, "question": question})


def answer_stream(
    db: Session,
    question: str,
    llm: ChatGoogleGenerativeAI,
) -> Iterator[str]:
    context = get_context(db, question)

    if not context:
        yield "The knowledge base does not contain information to answer this question."
        return

    prompt = ChatPromptTemplate.from_messages([
        ("system", SYSTEM_PROMPT),
        ("human", "Context: {context}. Question: {question}")
    ])

    chain = prompt | llm

    for chunk in chain.stream({"context": context, "question": question}):
        yield chunk.text
