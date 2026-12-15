import os
import sys
from typing import Optional
from fastapi import FastAPI, HTTPException

# Make sure backend folder is on Python path so student_manager can import student
CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))
if CURRENT_DIR not in sys.path:
    sys.path.append(CURRENT_DIR)

from student import Student
from student_manager import StudentManager
from schemas import StudentCreate, StudentUpdate

app = FastAPI(title="Student Record Management API")

# Point storage files to the data/ folder
os.makedirs("data", exist_ok=True)
manager = StudentManager(
    data_file="data/students.json",
    report_file="data/report.txt"
)


@app.get("/")
def home():
    return {"status": "running", "message": "Student Record Management API"}


@app.post("/students")
def add_student(data: StudentCreate):
    try:
        student = Student(
            data.roll_no,
            data.name,
            data.age,
            data.department,
            data.marks
        )
        manager.add_student(student)
        return {"message": "Student added successfully", "student": student.to_dict()}
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@app.get("/students")
def get_students(sort_by: Optional[str] = None):
    students = manager.get_all_students(sort_by=sort_by)
    return [s.to_dict() for s in students]


@app.get("/students/top")
def get_top_students(limit: int = 3):
    top = manager.get_top_students(n=limit)
    return [s.to_dict() for s in top]



@app.get("/students/{roll_no}")
def search_student(roll_no: str):
    student = manager.search_student(roll_no)
    if student is None:
        raise HTTPException(status_code=404, detail="Student not found")
    return student.to_dict()


@app.put("/students/{roll_no}")
def update_student(roll_no: str, data: StudentUpdate):
    try:
        updated = manager.update_student(
            roll_no,
            name=data.name,
            age=data.age,
            department=data.department,
            marks=data.marks
        )
        if not updated:
            raise HTTPException(status_code=404, detail="Student not found")
        return {"message": "Student updated successfully"}
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@app.delete("/students/{roll_no}")
def delete_student(roll_no: str):
    deleted = manager.delete_student(roll_no)
    if not deleted:
        raise HTTPException(status_code=404, detail="Student not found")
    return {"message": "Student deleted successfully"}


@app.post("/report")
def generate_report():
    report_text = manager.generate_report()
    return {"report": report_text}
