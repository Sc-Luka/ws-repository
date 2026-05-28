from dataclasses import dataclass
from typing import Protocol, Any
# from repos.in_memory import InMemoryRepository
# from repos.json_repo import JsonRepository
from repos.db import SqliteRepository


@dataclass
class User:
    name: str
    email: str
    age: int


class Repository(Protocol):
    def save(self, user: dict[str, Any]) -> None: ...
    def find_by_email(self, email: str) -> dict[str, Any] | None: ...


class UserService:
    def __init__(self, repository: Repository):
        self.repository = repository

    def register(self, user: User) -> None:
        self.repository.save(user.__dict__)

    def find_by_email(self, email: str) -> User:
        data = self.repository.find_by_email(email)
        if data is None:
            raise ValueError(f"user not found: {email}")
        return User(**data)


if __name__ == "__main__":
    user1 = User("Alice", "alice@example.com", 30)

    # in_memory_repo = InMemoryRepository()
    # user_service1 = UserService(in_memory_repo)
    # json_repo = JsonRepository("users.json")
    # user_service2 = UserService(json_repo)
    # user_service2.register(user1)
    # print(user_service2.find_by_email("alice@example.com"))

    sqlite_repo = SqliteRepository("users.db")
    user_service = UserService(sqlite_repo)

    new_user = User(name="Bob", email="Bob@example.com", age=30)

    try:
        user_service.register(new_user)
        print(f"Successfully registered {new_user.name}!")
    except ValueError as e:
        print(f"Registration failed: {e}")

    retrieved_user = user_service.find_by_email("Bob@example.com")
    print(f"Retrieved user from database: {retrieved_user}")
