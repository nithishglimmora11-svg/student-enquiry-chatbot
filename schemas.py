
from pydantic import BaseModel, Field


# Student registration validation
class StudentCreate(BaseModel):

    name: str = Field(min_length=2, max_length=100)

    course: str = Field(min_length=2, max_length=100)

    location: str | None = Field(default=None, max_length=100)


# Chat message validation
class ChatRequest(BaseModel):

    student_id: int

    message: str = Field(min_length=1, max_length=2000)
