from fastapi import APIRouter
from database import SessionLocal

from schemas.student_schema import StudentCreate

from fastapi import Depends

from auth.oauth2 import verify_token


from crud.student_crud import (
    create_student,
    get_students,
    update_student,
    delete_student
)

router = APIRouter()


@router.post("/students")
def add_student(student: StudentCreate,user:str=Depends(verify_token)):

    db = SessionLocal()

    return create_student(db, student)


@router.get("/students")
def all_students(user:str=Depends(verify_token)):

    db = SessionLocal()

    return get_students(db)


@router.put("/students/{id}")
def edit_student(id: int, student: StudentCreate,user:str=Depends(verify_token)):

    db = SessionLocal()

    return update_student(db, id, student)


@router.delete("/students/{id}")
def remove_student(id: int,user:str=Depends(verify_token)):

    db = SessionLocal()

    return delete_student(db, id)