from fastapi import APIRouter
from database import SessionLocal
from fastapi import Depends
from auth.oauth2 import verify_token

from schemas.teacher_schema import TeacherCreate

from crud.teacher_crud import (
    create_teacher,
    get_teachers,
    update_teacher,
    delete_teacher
)

router = APIRouterrouter = APIRouter(dependencies=[Depends(verify_token)])



@router.post("/teachers")
def add_teacher(teacher: TeacherCreate):

    db = SessionLocal()

    return create_teacher(db, teacher)


@router.get("/teachers")
def all_teachers():

    db = SessionLocal()

    return get_teachers(db)


@router.put("/teachers/{id}")
def edit_teacher(id: int, teacher: TeacherCreate):

    db = SessionLocal()

    return update_teacher(db, id, teacher)


@router.delete("/teachers/{id}")
def remove_teacher(id: int):

    db = SessionLocal()

    return delete_teacher(db, id)