from typing import Optional
from pydantic import BaseModel


class StudentCreate(BaseModel):
    roll_no: str
    name: str
    age: int
    department: str
    marks: float


class StudentUpdate(BaseModel):
    name: Optional[str] = None
    age: Optional[int] = None
    department: Optional[str] = None
    marks: Optional[float] = None
