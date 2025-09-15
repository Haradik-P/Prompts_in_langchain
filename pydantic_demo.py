from pydantic import BaseModel, EmailStr
from typing import Optional

class Student(BaseModel):
    name: str
    age: Optional[int] = None
    email: EmailStr    # lowercase field name

new_student = {'name': 'nitish', 'age': 32, 'email': 'abc@gmail.com'}
student = Student(**new_student)
print(student)
