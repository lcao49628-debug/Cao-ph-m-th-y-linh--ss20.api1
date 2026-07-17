from fastapi import FastAPI

from database import Base
from database import engine

from routers.student_router import router as student_router

from models.classroom_model import ClassRoomModel
from models.student_model import StudentModel


Base.metadata.create_all(
    bind=engine
)

app = FastAPI()

app.include_router(
    student_router
)