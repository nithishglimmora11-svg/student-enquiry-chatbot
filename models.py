
from sqlalchemy import (
    Column,
    Integer,
    String,
    Text,
    DateTime,
    ForeignKey
)
from sqlalchemy.sql import func

from database import Base


# Student table
class Student(Base):

    __tablename__ = "students"

    id = Column(Integer, primary_key=True, index=True)

    name = Column(String(100), nullable=False)

    course = Column(String(100), nullable=False)

    location = Column(String(100))

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now()
    )


# Message table
class Message(Base):

    __tablename__ = "messages"

    id = Column(Integer, primary_key=True, index=True)

    student_id = Column(
        Integer,
        ForeignKey("students.id"),
        nullable=False
    )

    user_message = Column(Text, nullable=False)

    bot_response = Column(Text, nullable=False)

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now()
    )
