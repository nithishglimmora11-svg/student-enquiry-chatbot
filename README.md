
# Student Enquiry Chatbot

A rule-based chatbot application designed to answer
student enquiries about courses, fees, internships,
certificates and training programs.

## Technologies Used

- Python
- FastAPI
- PostgreSQL
- SQLAlchemy
- HTML
- CSS
- JavaScript

## Features

- Student registration
- Rule-based keyword matching
- FAQ knowledge base using JSON
- Student conversation history
- PostgreSQL database integration
- FastAPI backend
- Responsive chatbot interface

## Project Structure

student-enquiry-chatbot/
- frontend/
- main.py
- chatbot.py
- database.py
- models.py
- schemas.py
- faq.json
- requirements.txt

## Installation

1. Clone the repository.

2. Create a virtual environment:

   python -m venv venv

3. Activate the environment:

   Windows:
   venv\Scripts\activate

4. Install dependencies:

   pip install -r requirements.txt

5. Create a `.env` file and configure DATABASE_URL.

6. Create the PostgreSQL database:
   student_enquiry_db

7. Run the application:

   uvicorn main:app --reload

8. Open:

   http://127.0.0.1:8000

## Note

This is an educational rule-based chatbot project.
