from pydantic import BaseModel,Field
from typing import Optional

class StudentCreate(BaseModel):
    name:str
    age:int=Field(le=30,ge=18)
    roll:int
    session:str
    email:str
    math_score:int=Field(le=100,ge=0)
    history_score:int=Field(le=100,ge=0)
    english_score:int=Field(le=100,ge=0)

    def to_student_dict(self):
        return self.model_dump(exclude={"math_score","history_score","english_score"})
