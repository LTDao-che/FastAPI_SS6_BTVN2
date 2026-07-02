from fastapi import FastAPI
from pydantic import BaseModel, EmailStr

app = FastAPI()


class Student(BaseModel):
    code: str
    name: str
    email: EmailStr
    age: int


students = [
    {"id": 1, "code": "SV001", "name": "Nguyen Van A", "email": "a@gmail.com", "age": 20},
    {"id": 2, "code": "SV002", "name": "Tran Thi B", "email": "b@gmail.com", "age": 22},
    {"id": 3, "code": "SV003", "name": "Le Van C", "email": "c@gmail.com", "age": 18}
]


@app.post("/students")
def create_student(student: Student):
    for s in students:
        if s["code"] == student.code:
            return {"message": "Student code already exists"}

    if student.name.strip() == "":
        return {"message": "Name cannot be empty"}

    if student.age <= 0:
        return {"message": "Age must be greater than 0"}

    new_student = student.model_dump()
    new_student["id"] = len(students) + 1
    students.append(new_student)

    return new_student


@app.get("/students")
def get_students(keyword: str = None, min_age: int = None, max_age: int = None):
    result = students

    if keyword:
        keyword = keyword.lower()
        result = [
            s for s in result
            if keyword in s["name"].lower()
            or keyword in s["code"].lower()
            or keyword in s["email"].lower()
        ]

    if min_age is not None:
        result = [s for s in result if s["age"] >= min_age]

    if max_age is not None:
        result = [s for s in result if s["age"] <= max_age]

    return result


@app.get("/students/{student_id}")
def get_student(student_id: int):
    for student in students:
        if student["id"] == student_id:
            return student

    return {"message": "Student not found"}


@app.put("/students/{student_id}")
def update_student(student_id: int, student: Student):
    for s in students:
        if s["id"] != student_id and s["code"] == student.code:
            return {"message": "Student code already exists"}

    for s in students:
        if s["id"] == student_id:
            s["code"] = student.code
            s["name"] = student.name
            s["email"] = student.email
            s["age"] = student.age
            return s

    return {"message": "Student not found"}


@app.delete("/students/{student_id}")
def delete_student(student_id: int):
    for student in students:
        if student["id"] == student_id:
            students.remove(student)
            return {"message": "Deleted successfully"}

    return {"message": "Student not found"}