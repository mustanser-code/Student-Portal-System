from database import Local
from model import Student
db = Local()

try:
    s = Student(
        name = "mustanser",
        email = "muhammad@gamil.com",
        department= "COMPUTER SCIENCE"
    )
    db.add(s)
    db.commit()
    db.refresh(s)

finally:
    db.close()


