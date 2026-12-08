
from pathlib import Path

from fastapi import FastAPI, Depends, HTTPException
from fastapi.staticfiles import StaticFiles
from sqlalchemy.orm import Session

import models

from database import Base, engine, get_db
from schemas import StudentCreate, ChatRequest
from chatbot import chatbot_response


# Create database tables if they do not exist
Base.metadata.create_all(bind=engine)


# Create FastAPI application
app = FastAPI(
    title="Student Enquiry Chatbot",
    description="A rule-based chatbot for student enquiries"
)


# Health check API
@app.get("/api/health")
def health_check():

    return {
        "status": "running",
        "message": "Student Enquiry Chatbot API is working"
    }


# Register a student
@app.post("/api/students")
def create_student(
    student: StudentCreate,
    db: Session = Depends(get_db)
):

    new_student = models.Student(
        name=student.name.strip(),
        course=student.course.strip(),
        location=(
            student.location.strip()
            if student.location else None
        )
    )

    db.add(new_student)
    db.commit()
    db.refresh(new_student)

    return {
        "message": "Student registered successfully",
        "student_id": new_student.id,
        "name": new_student.name,
        "course": new_student.course
    }


# Get student details
@app.get("/api/students/{student_id}")
def get_student(
    student_id: int,
    db: Session = Depends(get_db)
):

    student = db.query(models.Student).filter(
        models.Student.id == student_id
    ).first()

    if not student:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    return {
        "id": student.id,
        "name": student.name,
        "course": student.course,
        "location": student.location
    }


# Send message to chatbot
@app.post("/api/chat")
def chat(
    request: ChatRequest,
    db: Session = Depends(get_db)
):

    # Check whether student exists
    student = db.query(models.Student).filter(
        models.Student.id == request.student_id
    ).first()

    if not student:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    # Get chatbot response
    answer = chatbot_response(request.message)

    # Save conversation in database
    new_message = models.Message(
        student_id=student.id,
        user_message=request.message,
        bot_response=answer
    )

    db.add(new_message)
    db.commit()
    db.refresh(new_message)

    return {
        "student_name": student.name,
        "user_message": request.message,
        "bot_response": answer
    }


# Retrieve conversation history
@app.get("/api/students/{student_id}/messages")
def get_messages(
    student_id: int,
    db: Session = Depends(get_db)
):

    student = db.query(models.Student).filter(
        models.Student.id == student_id
    ).first()

    if not student:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    messages = db.query(models.Message).filter(
        models.Message.student_id == student_id
    ).order_by(
        models.Message.id.asc()
    ).all()

    return [
        {
            "user_message": message.user_message,
            "bot_response": message.bot_response,
            "created_at": (
                message.created_at.isoformat()
                if message.created_at else None
            )
        }
        for message in messages
    ]


# Basic admin enquiry endpoint
# Learning/demo use only: protect this endpoint before deployment.
@app.get("/api/admin/enquiries")
def get_enquiries(
    db: Session = Depends(get_db)
):

    students = db.query(models.Student).order_by(
        models.Student.id.desc()
    ).all()

    return [
        {
            "id": student.id,
            "name": student.name,
            "course": student.course,
            "location": student.location
        }
        for student in students
    ]


# Serve frontend files.
# IMPORTANT: Keep this mount LAST.
FRONTEND_DIR = Path(__file__).parent / "frontend"

app.mount(
    "/",
    StaticFiles(directory=str(FRONTEND_DIR), html=True),
    name="frontend"
)
