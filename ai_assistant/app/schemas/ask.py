from pydantic import BaseModel, Field
from app.ai.workflow import Category
from app.config import settings


class ChatRequest(BaseModel):
    question: str = Field(min_length=1, max_length=settings.max_question_chars)


class AgentRequest(BaseModel):
    question: str = Field(min_length=1, max_length=settings.max_question_chars)
    thread_id: str = Field(min_length=1, max_length=128)


class ChatResponse(BaseModel):
    answer: str
    source_ids: list[int] = Field(
        description="IDs of knowledge documents used"
    )
    needs_human_support: bool = Field(
        description="Whether human support is recommended"
    )


class AgentResponse(BaseModel):
    answer: str
    ticket_id: int | None


class WorkflowResponse(BaseModel):
    category: Category
    answer: str
