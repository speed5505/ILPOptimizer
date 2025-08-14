from fastapi import FastAPI, APIRouter
from pydantic import BaseModel

router = APIRouter()

students = {
    1: {"name": "Alice", "age": 20}
}

@router.get("/")
def index():
    return {"Hello000": "World"}

@router.get("/student/{student_id}")
def get_student(student_id: int):
    if student_id in students:
        return students[student_id]
    else:
        return {"error": "Student not found"}
    
