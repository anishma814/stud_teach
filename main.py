from fastapi import FastAPI

from routers.student_router import (
    router as student_router
)

from routers.teacher_router import (
    router as teacher_router
)

from routers.auth_router import (
    router as auth_router
)

app = FastAPI()

app.include_router(student_router)

app.include_router(teacher_router)

app.include_router(auth_router)

######################################
from database import engine

from models.student import Student
from models.teacher import Teacher
from models.user import User

Student.metadata.create_all(bind=engine)

Teacher.metadata.create_all(bind=engine)

User.metadata.create_all(bind=engine)