from fastapi import FastAPI , HTTPException
from model import Student, course
from database import Engine, base , Local
from schema import validstudent
from sqlalchemy import select
from database import get_db
from sqlalchemy.exc import IntegrityError
base.metadata.create_all(bind=Engine)
app  = FastAPI()
@app.get("/student")
def allstudent():
    db = Local()
    try:
        statment = select(Student)
        students = db.scalars(statment).all()
        return students
    finally:
        db.close()
@app.post("/student/new")
def new_student(student:validstudent):
    db = Local()
    try:
        new_student = Student(
            name = student.name,
            email = student.email,
            department=student.department
        )
        db.add(new_student)
        db.commit()
        db.refresh(new_student)
        return {
            "message":"Student create sucessfully!",
            "student":{
                "id":new_student.id,
                "name":new_student.name,
                "email":new_student.email,
                "department":new_student.department
            }
        }
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code = 409,
            detail = "A student with this Gmail exists"
        )
    finally:
        db.close()
@app.delete("/student/{student_id}")
def remove(student_id : int):
    db = Local()
    try:
        student = db.get(Student, student_id)
        if student is None:
            raise HTTPException(
                status_code = 404,
                detail = "student Not found"
            )
        db.delete(student)
        db.commit()
        return{
            "Message":"Student Delete Successfully!",
            "Delete_student ": {
                "id": student.id
            }
        }
    finally:
        db.close()
@app.get("/student/{student_id}")
def getstudent(student_id : int):
    db = Local()
    try:
        statement = select(Student)
        student = db.get(Student , student_id)
        if student is None:
            raise HTTPException(
                status_code = 404,
                detail="student not found"
            )
        return {
            "Student ID" : student
        }
    finally:
        db.close()
@app.put("/Student/{student_id}")
def updateStudent(student_id:int , student_data : validstudent):
    db = Local()
    try:
        existing_student = db.get(Student,student_id)
        if existing_student is None:
            raise HTTPException(
                    status_code =404,
                    detail = "student not found"
            )
        existing_student.name = student_data.name
        existing_student.email = student_data.email
        existing_student.department = student_data.department
        return {
                    "Student": existing_student,
                    "student_id" : existing_student.id,
                    "Name":existing_student.name,
                    "email":existing_student.email,
                    "department":existing_student.department
        }
    finally:
        db.close()