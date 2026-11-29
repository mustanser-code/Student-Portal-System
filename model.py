from database import base
from sqlalchemy import Column, Integer, String

class Student(base):
    __tablename__ = "students"

    id = Column(Integer, primary_key = True, index = True)
    name = Column(String(20))
    email = Column(String(100),unique = True , nullable= False)
    department = Column(String(20))

class course(base):

    __tablename__ = "Course"
    course_id = Column(Integer , primary_key = True, index = True)
    title = Column(String(50),nullable = True)
    credit_hr = Column(String(20),nullable = True)
    course_code = Column(String(20),unique = True, nullable = True)
    department = Column(String(50),nullable = True)

