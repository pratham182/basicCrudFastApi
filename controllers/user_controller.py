from fastapi import APIRouter
from schemas.user_schema import UserCreate


from services.user_service import *

router = APIRouter()


@router.post("/user")
def create_user_route(user: UserCreate):
    return create_user_service(user)


@router.get("/user")
def get_user_route(id: int):
    return read_user_service(id)


@router.put("/user")
def update_user_route(id: int, name: str, department: str, salary: int):
    return update_user_service(id, name, department, salary)


@router.delete("/user")
def delete_user_route(id: int):
    return delete_user_service(id)
