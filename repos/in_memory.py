from typing import Any


class InMemoryRepository:
    def __init__(self):
        self.all_data: dict[str, dict[str, Any]] = {}

    def save(self, user: dict[str, Any]) -> None:
        if user['email'] in self.all_data:
            raise ValueError("duplicate email")
        self.all_data[user['email']] = user

    def find_by_email(self, email: str) -> dict[str, Any] | None:
        return self.all_data.get(email)
