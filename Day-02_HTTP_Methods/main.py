from fastapi import FastAPI
from pydantic import BaseModel

# Create FastAPI application
app = FastAPI(
    title="Student CRUD API",
    description="Day 02 - Learning HTTP Methods in FastAPI",
    version="1.0.0"
)

# -------------------------------
# Fake Database (Python List)
# -------------------------------

students = [
    {
        "id": 1,
        "name": "Bholu",
        "course": "Python"
    },
    {
        "id": 2,
        "name": "Anuj",
        "course": "Java"
    }
]


# -------------------------------
# Pydantic Model
# -------------------------------

class Student(BaseModel):
    id: int
    name: str
    course: str


# ==========================================
# GET
# Get all students
# ==========================================

@app.get("/")
def home():
    return {
        "message": "Welcome to Day 02 - HTTP Methods"
    }


@app.get("/students")
def get_students():
    return {
        "students": students
    }


# ==========================================
# GET by ID
# ==========================================

@app.get("/students/{student_id}")
def get_student(student_id: int):

    for student in students:
        if student["id"] == student_id:
            return student

    return {
        "message": "Student not found"
    }


# ==========================================
# POST
# Add Student
# ==========================================

@app.post("/students")
def add_student(student: Student):

    students.append(student.model_dump())

    return {
        "message": "Student Added Successfully",
        "student": student
    }


# ==========================================
# PUT
# Update Student
# ==========================================

@app.put("/students/{student_id}")
def update_student(student_id: int, updated_student: Student):

    for index, student in enumerate(students):

        if student["id"] == student_id:

            students[index] = updated_student.model_dump()

            return {
                "message": "Student Updated Successfully",
                "student": updated_student
            }

    return {
        "message": "Student not found"
    }


# ==========================================
# DELETE
# Delete Student
# ==========================================

@app.delete("/students/{student_id}")
def delete_student(student_id: int):

    for student in students:

        if student["id"] == student_id:

            students.remove(student)

            return {
                "message": "Student Deleted Successfully"
            }

    return {
        "message": "Student not found"
    }
    