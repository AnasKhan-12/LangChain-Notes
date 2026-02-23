# there is no validation in typedict hoskta ha apny 1 key ka format str define kia ha LLM apko str ma output na dy...
# so to apply validation we use pydantic data method

from pydantic import BaseModel, EmailStr, Field

from typing import Optional

class Student(BaseModel):

    name: str = 'nitish'  # in pydantic module we can have default values

    age: Optional[int] = None   # Optional Method....agr age defined hua to output m show hojyga werna none return hga
    
    #new_student = {'age':'32'} It has typecoercing method...it will automatically change "32" to 32 (int)
    
    email: EmailStr  # built-in validation
    
    #field function: default values,constraint,description,regex expressions
    cgpa: float = Field(gt=0, lt=10, default=5, description='A decimal value representing the cgpa of the student')


new_student = {'age':'32', 'email':'abc@gmail.com'}

student = Student(**new_student)    #The double asterisk ** is the dictionary unpacking operator in Python.

# pydantic object can be converted into dictionary or json
student_dict = dict(student)

print(student_dict['age'])

student_json = student.model_dump_json()