import pytest
import os
import gc
from repos.db import SqliteRepository
from typing import Any, Iterator

TEST_DB = "test_users.db"


@pytest.fixture()
def sqlite_repo() -> Iterator[SqliteRepository]:
    repo: SqliteRepository = SqliteRepository(TEST_DB)

    yield repo

    del repo

    gc.collect()

    if os.path.exists(TEST_DB):
        os.remove(TEST_DB)


def test_sqlite_save_and_find_success(sqlite_repo: SqliteRepository) -> None:
    user_data: dict[str, Any] = {"name": "Bob",
                                 "email": "bob@example.com", "age": 25}

    sqlite_repo.save(user_data)
    result: dict[str, Any] | None = sqlite_repo.find_by_email(
        "bob@example.com")

    assert result is not None
    assert result["name"] == "Bob"
    assert result["email"] == "bob@example.com"
    assert result["age"] == 25


def test_sqlite_duplicate_email_raises_integrity_error(sqlite_repo: SqliteRepository) -> None:
    user1: dict[str, Any] = {"name": "Nick",
                             "email": "Nick@example.com", "age": 25}
    user2: dict[str, Any] = {"name": "Robert",
                             "email": "Nick@example.com", "age": 30}

    sqlite_repo.save(user1)

    with pytest.raises(ValueError, match="duplicate email"):
        sqlite_repo.save(user2)


def test_sqlite_find_by_email_returns_none_if_missing(sqlite_repo: SqliteRepository) -> None:
    result: dict[str, Any] | None = sqlite_repo.find_by_email(
        "missing@example.com")

    assert result is None
