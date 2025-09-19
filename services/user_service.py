from repositories.user_repository import *


def create_user_service(user):
    return createUser(user.name, user.department, user.salary)


def update_user_service(id: int, name: str, department: str, salary: int):
    return updateUser(id, name, department, salary)


def read_user_service(id: int):
    return readUser(id)


def delete_user_service(id: int):
    return deleteUser(id)
