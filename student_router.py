from database import Base 
from sqlalchemy import Column , Integer , String , ForeignKey
from sqlalchemy.orm import relationship

class StudentModel(Base): 
    __tablename__ = "students"

    id = Column(Integer,primary_key=True)
    student_code = Column(String(50),nullable=False)
    full_name = Column(String(50),nullable=False)
    email = Column(String(50),nullable=False)
    class_id = Column(Integer,ForeignKey("classrooms.id"),nullable=False)

    classroom = relationship(
        "ClassRoomModel",
        back_populates="students"
    )