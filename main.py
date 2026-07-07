from fastapi import FastAPI

app = FastAPI()


# 1. Home API
@app.get("/")
def home():
    return {
        "message": "Welcome to my first FastAPI assignment"
    }


# 2. About API
@app.get("/about")
def about():
    return {
        "student_name": "Bhawna Manhas",
        "course": "FastAPI",
        "topic": "First API Assignment",
        "status": "Learning"
    }


# 3. Trainer API
@app.get("/trainer")
def trainer():
    return {
        "name": "Hemanth",
        "role": "Trainer",
        "subject": "FastAPI"
    }


# 4. Courses API
@app.get("/courses")
def courses():
    return [
        {
            "id": 1,
            "name": "Python Basics",
            "duration": "1 week"
        },
        {
            "id": 2,
            "name": "FastAPI",
            "duration": "2 weeks"
        },
        {
            "id": 3,
            "name": "SQL Basics",
            "duration": "1 week"
        }
    ]


# 5. Students API
@app.get("/students")
def students():
    return [
        {
            "id": 1,
            "name": "Akhil",
            "course": "Python",
            "city": "Hyderabad"
        },
        {
            "id": 2,
            "name": "Sai",
            "course": "FastAPI",
            "city": "Vijayawada"
        },
        {
            "id": 3,
            "name": "Bhawna",
            "course": "CSE",
            "city": "Jammu"
        },
        {
            "id": 4,
            "name": "Harshita",
            "course": "Python",
            "city": "Jammu"
        },
        {
            "id": 5,
            "name": "Akshara",
            "course": "FastAPI",
            "city": "Jammu"
        }
    ]


# 6. College API
@app.get("/college")
def college():
    return {
        "college_name": "MIET",
        "location": "Jammu",
        "department": "Computer Science",
        "current_module": "FastAPI Basics"
    }


# 7. Technologies API
@app.get("/technologies")
def technologies():
    return [
        "Python",
        "FastAPI",
        "JSON",
        "HTTP",
        "REST API"
    ]