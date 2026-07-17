from fastapi import APIRouter
from fastapi import Depends
from fastapi import Request
from sqlalchemy.orm import Session

from database import get_db

from schemas.student_schema import CreateStudentRequest

from services.student_service import (
    get_all_students_service,
    create_student_service
)

router = APIRouter(
    prefix="/students",
    tags=["Students"]
)


@router.get("")
def get_all_students(
        request: Request,
        db: Session = Depends(get_db)
):
    students = get_all_students_service(db)

    data = []

    for student in students:
        data.append(
            {
                "id": student.id,
                "student_code": student.student_code,
                "full_name": student.full_name,
                "email": student.email,
                "classroom": {
                    "id": student.classroom.id,
                    "class_code": student.classroom.class_code,
                    "class_name": student.classroom.class_name
                }
            }
        )


    return {
        "statusCode": 200,
        "message": "Lấy danh sách sinh viên thành công!",
        "data": data,
        "error": None,
        "path": request.url.path
    }


@router.post("")
def create_student(payload: CreateStudentRequest,request: Request,db: Session = Depends(get_db)):
    result = create_student_service(payload=payload,db=db)

    if isinstance(result, dict):
        return result

    return {
        "statusCode": 201,
        "message": "Thêm mới sinh viên thành công!",
        "data": result,
        "error": None,
        "path": request.url.path
    }