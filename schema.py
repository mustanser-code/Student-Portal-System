from pydantic import BaseModel

class validstudent(BaseModel):
    name : str 
    email : str 
    department: str
class CourseCreate(BaseModel):
    title: str 
    credit_hr: int
    department:str
