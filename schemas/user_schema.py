from pydantic import BaseModel


class UserCreate(BaseModel):
    name: str
    department: str
    salary: int
